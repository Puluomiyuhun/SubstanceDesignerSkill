"""Typed Designer commands, dispatched exclusively on the application main thread.

Runtime discovery is authoritative for definitions, properties, ports and enums.
No endpoint evaluates caller-supplied Python. Compatible with SD14/Python 3.11.
"""
import importlib
import math
import os
import re
import threading

import sd
from sd.api.apiexception import APIException
from sd.api.sdgraph import SDGraph
from sd.api.sbs.sdsbscompgraph import SDSBSCompGraph
from sd.api.sdproperty import SDPropertyCategory as Cat
from sd.api.sdproperty import SDPropertyInheritanceMethod as Inheritance
from sd.api.sdbasetypes import float2
from sd.api.sdvalueenum import SDValueEnum
from sd.api.sdvaluearray import SDValueArray
from sd.api.sdtypearray import SDTypeArray
from sd.api.sdvaluestruct import SDValueStruct
from sd.api.sdvalueusage import SDValueUsage
from sd.api.sdtypeusage import SDTypeUsage
from sd.api.sdusage import SDUsage

BLEND_MODE_ALIASES = {"subtract": "substract", "add_sub": "addsub", "soft_light": "softlight"}
CATEGORIES = {"input": Cat.Input, "output": Cat.Output, "annotation": Cat.Annotation}
SCALARS = {"Bool", "Int", "Float", "Double", "String"}
VECTORS = {
    **{kind + str(size): (kind.lower() + str(size), kind, size)
       for kind in ("Bool", "Int", "Float", "Double") for size in (2, 3, 4)},
    "ColorRGB": ("ColorRGB", "Float", 3), "ColorRGBA": ("ColorRGBA", "Float", 4),
}


def _app():
    return sd.getContext().getSDApplication()


def _manager():
    return _app().getPackageMgr()


def _required(params, key):
    value = params.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError("{} must be a nonempty string".format(key))
    return value


def _category(value="input"):
    if not isinstance(value, str) or value.lower() not in CATEGORIES:
        raise ValueError("category must be input, output, or annotation")
    return CATEGORIES[value.lower()]


def _absolute_path(value, extensions=None):
    if not isinstance(value, str) or not os.path.isabs(value):
        raise ValueError("An absolute path is required")
    path = os.path.realpath(value)
    if extensions and os.path.splitext(path)[1].lower() not in extensions:
        raise ValueError("Expected file extension: " + ", ".join(extensions))
    return path


def _path_key(path):
    return os.path.normcase(os.path.realpath(path)) if path else ""


def _packages():
    return list(_manager().getPackages())


def _package_info(package):
    return {"package_uid": package.getUID(), "package_path": package.getFilePath()}


def _load_package(path):
    path = _absolute_path(path, (".sbs", ".sbsar"))
    if not os.path.isfile(path):
        raise ValueError("Package file does not exist: " + path)
    for package in _packages():
        if _path_key(package.getFilePath()) == _path_key(path):
            return package
    # Do not reload an open package or discard its unsaved changes.
    return _manager().loadUserPackage(path, True, False)


def _selected_package(params):
    uid, path = params.get("package_uid"), params.get("package_path")
    if not uid and not path:
        return None
    matches = [p for p in _packages() if (not uid or p.getUID() == uid)
               and (not path or _path_key(p.getFilePath()) == _path_key(path))]
    if not matches:
        raise ValueError("No loaded package matches package_uid/package_path")
    if len(matches) != 1:
        raise ValueError("Ambiguous package; supply package_uid and package_path")
    return matches[0]


def _graph_info(graph):
    info = _package_info(graph.getPackage())
    info.update(graph_id=graph.getIdentifier(), graph_url=graph.getUrl(),
                graph_class=type(graph).__name__, node_count=len(graph.getNodes()))
    return info


def _get_current_graph():
    ui = _app().getQtForPythonUIMgr()
    graph = ui.getCurrentGraph() if ui else None
    if graph is None:
        raise RuntimeError("No graph is open; use list_graphs and graph_id, or create_graph")
    return graph


def _get_graph(params):
    graph_id, package = params.get("graph_id"), _selected_package(params)
    if not graph_id:
        if package is not None:
            graphs = [r for r in package.getChildrenResources(True) if isinstance(r, SDGraph)]
            if len(graphs) != 1:
                raise ValueError("Package has {} graphs; supply graph_id".format(len(graphs)))
            return graphs[0]
        return _get_current_graph()
    candidates = []
    for pkg in ([package] if package is not None else _packages()):
        for resource in pkg.getChildrenResources(True):
            if isinstance(resource, SDGraph) and graph_id in (resource.getIdentifier(), resource.getUrl()):
                candidates.append(resource)
    if not candidates:
        # Property/function graphs may not be top-level package resources.
        try:
            current = _get_current_graph()
            if graph_id in (current.getIdentifier(), current.getUrl()) and (
                    package is None or current.getPackage().getUID() == package.getUID()):
                candidates.append(current)
        except RuntimeError:
            pass
    if not candidates:
        raise ValueError("Graph not found: " + str(graph_id))
    if len(candidates) != 1:
        raise ValueError("Ambiguous graph_id {!r}; supply package_uid from list_graphs".format(graph_id))
    return candidates[0]


def _node(graph, node_id):
    if not isinstance(node_id, str) or not node_id:
        raise ValueError("node_id must be a nonempty string")
    node = graph.getNodeFromId(node_id)
    if node is None:
        raise ValueError("Node not found: " + node_id)
    return node


def _target(params):
    graph = _get_graph(params)
    return graph, _node(graph, params["node_id"]) if params.get("node_id") else graph


def _value_json(value):
    if value is None:
        return None
    if isinstance(value, SDValueEnum):
        return {"id": value.getValueId(), "value": value.get()}
    if isinstance(value, SDValueArray):
        return [_value_json(value.getItem(i)) for i in range(value.getSize())]
    if isinstance(value, SDValueStruct):
        return {p.getId(): _value_json(value.getPropertyValueFromId(p.getId()))
                for p in value.getType().getMembers()}
    if isinstance(value, SDValueUsage):
        usage = value.get()
        return {"name": usage.getName(), "components": usage.getComponents(),
                "color_space": usage.getColorSpace()}
    if hasattr(value, "get"):
        raw = value.get()
        if raw is None or isinstance(raw, (str, bool, int, float)):
            return raw
        if hasattr(raw, "_fields_"):
            return [getattr(raw, name) for name, unused in raw._fields_]
    return {"type": value.getType().getId(), "serializable": False}


def _checked_scalar(kind, raw):
    if kind == "Bool" and type(raw) is not bool:
        raise ValueError("Expected a JSON boolean")
    if kind == "Int" and (type(raw) is not int or not -(2 ** 31) <= raw < 2 ** 31):
        raise ValueError("Expected a signed 32-bit JSON integer")
    if kind in ("Float", "Double"):
        if type(raw) not in (int, float) or not math.isfinite(raw):
            raise ValueError("Expected a finite JSON number")
        if kind == "Float" and abs(raw) > 3.402823466e38:
            raise ValueError("Number exceeds float32 range")
        raw = float(raw)
    if kind == "String" and not isinstance(raw, str):
        raise ValueError("Expected a JSON string")
    return raw


def _typed_value(sd_type, raw):
    """Construct only whitelisted SD scalar/vector and recursive aggregate types."""
    if sd_type is None:
        raise ValueError("Property has no supported type")
    kind = type(sd_type).__name__.removeprefix("SDType")
    if kind == "Enum":
        if isinstance(raw, dict):
            raw = raw.get("id", raw.get("value"))
        enums = list(sd_type.getEnumerators())
        if isinstance(raw, str):
            ids = [p.getId() for p in enums]
            if raw not in ids:
                raise ValueError("Unknown enum value {!r}; expected {}".format(raw, ids))
            return SDValueEnum.sFromValueId(sd_type.getId(), raw)
        _checked_scalar("Int", raw)
        values = [p.getDefaultValue().get() for p in enums if p.getDefaultValue() is not None]
        if values and raw not in values:
            raise ValueError("Unknown enum number {}; expected {}".format(raw, values))
        return SDValueEnum.sFromValue(sd_type.getId(), raw)
    if kind == "Array":
        if not isinstance(raw, list):
            raise ValueError("Expected a JSON array")
        size = sd_type.getSize()
        if size and len(raw) != size:
            raise ValueError("Expected an array of length {}".format(size))
        result = SDValueArray.sNew(sd_type.getItemType(), 0)
        for item in raw:
            result.pushBack(_typed_value(sd_type.getItemType(), item))
        return result
    if kind == "Struct":
        if not isinstance(raw, dict):
            raise ValueError("Expected an object for a struct value")
        members = {p.getId(): p for p in sd_type.getMembers()}
        if set(raw) != set(members):
            raise ValueError("Struct requires exactly these fields: {}".format(list(members)))
        result = SDValueStruct.sNew(sd_type)
        for key, item in raw.items():
            result.setPropertyValueFromId(key, _typed_value(members[key].getType(), item))
        return result
    if kind == "Usage":
        if not isinstance(raw, dict):
            raise ValueError("Usage must be an object")
        name, components = _required(raw, "name"), raw.get("components", "R")
        if components not in ("R", "G", "B", "A", "RGB", "RGBA"):
            raise ValueError("Invalid usage components")
        color_space = raw.get("color_space", "Linear")
        if not isinstance(color_space, str):
            raise ValueError("color_space must be a string")
        return SDValueUsage.sNew(SDUsage.sNew(name, components, color_space))
    if kind in SCALARS:
        raw = _checked_scalar(kind, raw)
    elif kind in VECTORS:
        base_name, scalar_kind, size = VECTORS[kind]
        if not isinstance(raw, list) or len(raw) != size:
            raise ValueError("Expected an array of {} {} values".format(size, scalar_kind))
        raw = [_checked_scalar(scalar_kind, component) for component in raw]
        raw = getattr(importlib.import_module("sd.api.sdbasetypes"), base_name)(*raw)
    else:
        raise ValueError("Unsupported writable type {}. Connect texture ports instead".format(sd_type.getId()))
    # kind came from the fixed SCALARS/VECTORS allowlist, never client input.
    module = importlib.import_module("sd.api.sdvalue" + kind.lower())
    return getattr(module, "SDValue" + kind).sNew(raw)


def _property(owner, property_id, category):
    prop = owner.getPropertyFromId(property_id, category)
    if prop is None:
        raise ValueError("Unknown {} property {!r}".format(category.name, property_id))
    return prop


def _prepare_value(owner, property_id, raw, category=Cat.Input):
    prop = _property(owner, property_id, category)
    if prop.isReadOnly() or category == Cat.Output:
        raise ValueError("Property is read-only: " + property_id)
    current, default = owner.getPropertyValue(prop), prop.getDefaultValue()
    sd_type = (current.getType() if current is not None else
               default.getType() if default is not None else prop.getType())
    return prop, _typed_value(sd_type, raw)


def _set_properties(owner, properties, category=Cat.Input):
    if not isinstance(properties, dict):
        raise ValueError("properties must be an object keyed by property ID")
    prepared = [_prepare_value(owner, key, raw, category) for key, raw in properties.items()]
    old = [(p, owner.getPropertyValue(p)) for p, val in prepared]
    applied = 0
    try:
        for prop, value in prepared:
            owner.setPropertyValue(prop, value)
            applied += 1
    except (Exception, APIException):
        for prop, value in reversed(old[:applied]):
            if value is not None:
                owner.setPropertyValue(prop, value)
        raise


def _type_schema(sd_type, depth=0):
    if sd_type is None:
        return None
    schema = {"id": sd_type.getId(), "class": type(sd_type).__name__}
    if depth >= 5:
        return schema
    if hasattr(sd_type, "getEnumerators"):
        schema["enum_values"] = [{"id": p.getId(), "label": p.getLabel(),
                                  "value": _value_json(p.getDefaultValue())}
                                 for p in sd_type.getEnumerators()]
    if isinstance(sd_type, SDTypeArray):
        schema.update(item_type=_type_schema(sd_type.getItemType(), depth + 1), size=sd_type.getSize())
    if hasattr(sd_type, "getMembers"):
        schema["members"] = {p.getId(): _type_schema(p.getType(), depth + 1) for p in sd_type.getMembers()}
    return schema


def _property_info(owner, prop, values=True):
    sd_type = prop.getType()
    info = {"id": prop.getId(), "label": prop.getLabel(),
            "type": sd_type.getId() if sd_type is not None else None,
            "types": [_type_schema(t) for t in prop.getTypes()],
            "category": prop.getCategory().name.lower(),
            "connectable": prop.isConnectable(), "read_only": prop.isReadOnly(),
            "default": _value_json(prop.getDefaultValue())}
    if values:
        info["value"] = _value_json(owner.getPropertyValue(prop))
    return info


def _node_info(node):
    pos, definition, resource = node.getPosition(), node.getDefinition(), node.getReferencedResource()
    return {"node_id": node.getIdentifier(),
            "definition_id": definition.getId() if definition else None,
            "label": definition.getLabel() if definition else None,
            "resource_id": resource.getIdentifier() if resource else None,
            "resource_url": resource.getUrl() if resource else None, "position": [pos.x, pos.y]}


def _pagination(items, params):
    offset, limit = params.get("offset", 0), params.get("limit", 100)
    if type(offset) is not int or offset < 0 or type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("offset must be >= 0; limit must be 1..1000")
    return {"total": len(items), "offset": offset, "limit": limit, "items": items[offset:offset + limit]}


def cmd_ping(params):
    try:
        graph = _get_graph(params)
        return {"message": "Connected", "current_graph": graph.getIdentifier(),
                "node_count": len(graph.getNodes()), "graph": _graph_info(graph)}
    except RuntimeError:
        return {"message": "Connected; no graph is open", "current_graph": None, "node_count": 0}


def cmd_list_graphs(params):
    result = []
    for package in _packages():
        if params.get("package_uid") and params["package_uid"] != package.getUID():
            continue
        result.extend(_graph_info(r) for r in package.getChildrenResources(True) if isinstance(r, SDGraph))
    return {"graphs": result}


def _resolution(raw):
    if type(raw) is not int or not 1 <= raw <= 14:
        raise ValueError("resolution is a log2 integer 1..14 (10 = 1024)")
    return raw


def cmd_create_graph(params):
    identifier = _required(params, "identifier")
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", identifier):
        raise ValueError("identifier must use ASCII letters, digits, and underscores")
    # An existing package is selected explicitly by UID. Otherwise create a new one.
    package = _selected_package(params)
    new_package = package is None
    if new_package:
        package = _manager().newUserPackage()
    if any(r.getIdentifier() == identifier for r in package.getChildrenResources(True)):
        raise ValueError("Resource identifier already exists in selected package")
    graph = None
    try:
        graph = SDSBSCompGraph.sNew(package)
        graph.setIdentifier(identifier)
        if "resolution" in params:
            resolution = _resolution(params["resolution"])
            _set_properties(graph, {"$outputsize": [resolution, resolution]})
            graph.setPropertyInheritanceMethod(_property(graph, "$outputsize", Cat.Input), Inheritance.Absolute)
        if "label" in params:
            _set_properties(graph, {"label": params["label"]}, Cat.Annotation)
        if params.get("open", False):
            _app().getUIMgr().openResourceInEditor(graph)
        return _graph_info(graph)
    except (Exception, APIException):
        if graph is not None:
            graph.delete()
        # Keep an empty new package rather than invoke SD14 native unload.
        raise


def cmd_list_nodes(params):
    graph = _get_graph(params)
    return {"graph": _graph_info(graph), "nodes": [_node_info(n) for n in graph.getNodes()]}


def cmd_get_node(params):
    graph = _get_graph(params)
    node = _node(graph, _required(params, "node_id"))
    return {"graph": _graph_info(graph), "node": _node_info(node),
            "properties": cmd_get_node_properties(params)["properties"]}


def cmd_list_node_definitions(params):
    graph, query = _get_graph(params), str(params.get("query", "")).casefold()
    items = [{"definition_id": d.getId(), "label": d.getLabel(), "description": d.getDescription()}
             for d in graph.getNodeDefinitions()]
    if query:
        items = [d for d in items if query in " ".join(str(v) for v in d.values()).casefold()]
    return _pagination(items, params)


def cmd_get_node_definition(params):
    graph, identifier = _get_graph(params), _required(params, "definition_id")
    definition = next((d for d in graph.getNodeDefinitions() if d.getId() == identifier), None)
    if definition is None:
        raise ValueError("Definition unavailable in this graph: " + identifier)
    return {"definition_id": identifier, "label": definition.getLabel(), "description": definition.getDescription(),
            "properties": {name: [_property_info(definition, p, False)
                                  for p in (definition.getProperties(category) or [])]
                           for name, category in CATEGORIES.items()}}


def cmd_list_package_resources(params):
    package = _load_package(_required(params, "package_path"))
    query = str(params.get("query", "")).casefold()
    items = [{"resource_id": r.getIdentifier(), "resource_url": r.getUrl(),
              "resource_class": type(r).__name__, "instantiable": isinstance(r, SDSBSCompGraph)}
             for r in package.getChildrenResources(True)]
    if query:
        items = [r for r in items if query in (r["resource_id"] + " " + r["resource_url"]).casefold()]
    result = _pagination(items, params)
    result.update(_package_info(package))
    return result


def _instance_resource(params):
    package, identifier = _load_package(_required(params, "package_path")), _required(params, "resource_id")
    resources = list(package.getChildrenResources(True))
    matches = [r for r in resources if identifier in (r.getIdentifier(), r.getUrl())]
    if not matches:
        matches = [r for r in resources if r.getUrl().split("?", 1)[0].endswith("/" + identifier)]
    if len(matches) != 1:
        raise ValueError("Resource {!r} has {} matches; inspect list_package_resources".format(identifier, len(matches)))
    if not isinstance(matches[0], SDSBSCompGraph):
        raise ValueError("Only compositing graphs can be instantiated here; function resources need a function graph")
    return matches[0]


def _position(raw):
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError("position must be [x,y]")
    return float2(*[_checked_scalar("Float", x) for x in raw])


def cmd_create_node(params):
    # package_path is the SOURCE library; destination uses graph_id + package_uid.
    graph = _get_graph({k: v for k, v in params.items() if k != "package_path"})
    definition_id = params.get("definition_id")
    if bool(definition_id) == bool(params.get("package_path")):
        raise ValueError("Supply exactly one of definition_id or package_path + resource_id")
    position = _position(params.get("position", [0, 0]))
    resource = _instance_resource(params) if not definition_id else None
    if definition_id and not any(d.getId() == definition_id for d in graph.getNodeDefinitions()):
        raise ValueError("Definition unavailable in this graph: " + str(definition_id))
    node = None
    try:
        node = graph.newNode(definition_id) if definition_id else graph.newInstanceNode(resource)
        if node is None:
            raise RuntimeError("Designer did not create a node")
        node.setPosition(position)
        _set_properties(node, params.get("properties", {}))
        _set_properties(node, params.get("annotations", {}), Cat.Annotation)
        return {"graph": _graph_info(graph), **_node_info(node)}
    except (Exception, APIException):
        if node is not None:
            graph.deleteNode(node)
        raise


def cmd_get_node_properties(params):
    graph, owner = _target(params)
    categories = ({str(params["category"]).lower(): _category(params["category"])}
                  if params.get("category") else CATEGORIES)
    return {"graph": _graph_info(graph), "node_id": params.get("node_id"),
            "properties": {name: [_property_info(owner, p) for p in owner.getProperties(category)]
                           for name, category in categories.items()}}


def cmd_set_node_property(params):
    graph, owner = _target(params)
    identifier, category = _required(params, "property_id"), _category(params.get("category", "input"))
    if "value" not in params:
        raise ValueError("value is required")
    _set_properties(owner, {identifier: params["value"]}, category)
    return {"graph": _graph_info(graph), "node_id": params.get("node_id"),
            "property": _property_info(owner, _property(owner, identifier, category))}


def cmd_set_node_properties(params):
    graph, owner = _target(params)
    _set_properties(owner, params.get("properties"), _category(params.get("category", "input")))
    return {"graph": _graph_info(graph), "node_id": params.get("node_id"), "updated": list(params["properties"])}


def _connection_info(connection):
    return {"source_node_id": connection.getOutputPropertyNode().getIdentifier(),
            "source_property": connection.getOutputProperty().getId(),
            "target_node_id": connection.getInputPropertyNode().getIdentifier(),
            "target_property": connection.getInputProperty().getId()}


def _all_connections(graph):
    """Get canonical, forward SDConnection handles from output ports only.

    SD14's input-port query can return reversed wrappers whose disconnect()
    fails with ItemNotFound. Always traverse outputs, then filter destinations.
    """
    connections = []
    for node in graph.getNodes():
        for prop in node.getProperties(Cat.Output):
            if prop.isConnectable():
                connections.extend(node.getPropertyConnections(prop))
    return connections


def cmd_list_connections(params):
    graph = _get_graph(params)
    result = [_connection_info(c) for c in _all_connections(graph)]
    if params.get("node_id"):
        node_id = _node(graph, params["node_id"]).getIdentifier()
        result = [item for item in result if item["target_node_id"] == node_id]
    return {"connections": result}


def cmd_connect_nodes(params):
    graph = _get_graph(params)
    source, target = _node(graph, _required(params, "source_node_id")), _node(graph, _required(params, "target_node_id"))
    out_prop = _property(source, _required(params, "source_property"), Cat.Output)
    in_prop = _property(target, _required(params, "target_property"), Cat.Input)
    if not out_prop.isConnectable() or not in_prop.isConnectable():
        raise ValueError("Both selected properties must be connectable")
    existing = [c for c in _all_connections(graph)
                if c.getInputPropertyNode().getIdentifier() == target.getIdentifier()
                and c.getInputProperty().getId() == in_prop.getId()]
    if existing and not params.get("replace", False):
        raise ValueError("Target input is already connected; pass replace=true")
    disconnected = []
    try:
        for connection in existing:
            previous = _connection_info(connection)
            connection.disconnect()
            disconnected.append(previous)
        connection = source.newPropertyConnection(out_prop, target, in_prop)
        if connection is None:
            raise RuntimeError("Designer rejected the connection")
        return {"connection": _connection_info(connection)}
    except (Exception, APIException):
        for item in disconnected:
            _node(graph, item["source_node_id"]).newPropertyConnectionFromId(item["source_property"], target, item["target_property"])
        raise


def cmd_disconnect_node_property(params):
    graph = _get_graph(params)
    node = _node(graph, _required(params, "node_id"))
    category = _category(params.get("category", "input"))
    if category not in (Cat.Input, Cat.Output):
        raise ValueError("Only input or output ports have connections")
    prop = _property(node, _required(params, "property_id"), category)
    connections = []
    for connection in _all_connections(graph):
        info = _connection_info(connection)
        side, other_side = ("target", "source") if category == Cat.Input else ("source", "target")
        if info[side + "_node_id"] != node.getIdentifier() or info[side + "_property"] != prop.getId():
            continue
        if params.get("other_node_id") and info[other_side + "_node_id"] != params["other_node_id"]:
            continue
        connections.append(connection)
    for connection in connections:
        connection.disconnect()
    return {"disconnected": len(connections)}


def cmd_move_node(params):
    graph = _get_graph(params)
    node = _node(graph, _required(params, "node_id"))
    node.setPosition(_position(params.get("position")))
    return _node_info(node)


def cmd_delete_node(params):
    graph, identifier = _get_graph(params), _required(params, "node_id")
    graph.deleteNode(_node(graph, identifier))
    return {"deleted": identifier, "graph": _graph_info(graph)}


def cmd_set_output_usage(params):
    graph = _get_graph(params)
    node = _node(graph, _required(params, "node_id"))
    if node.getDefinition().getId() != "sbs::compositing::output":
        raise ValueError("node_id must identify an Output node")
    usages = params.get("usages")
    if usages is None:
        usage = _required(params, "usage")
        usages = [{"name": usage, "components": params.get("components", "RGBA" if usage in ("baseColor", "normal") else "R"),
                   "color_space": params.get("color_space", "sRGB" if usage == "baseColor" else "Linear")}]
    if not isinstance(usages, list) or not usages:
        raise ValueError("usages must be a nonempty array")
    value = SDValueArray.sNew(SDTypeUsage.sNew(), 0)
    for usage in usages:
        value.pushBack(_typed_value(SDTypeUsage.sNew(), usage))
    annotations = {key: params[key] for key in ("identifier", "label") if key in params}
    if "identifier" in annotations:
        for other in graph.getOutputNodes():
            if other.getIdentifier() != node.getIdentifier():
                other_id = other.getAnnotationPropertyValueFromId("identifier")
                if other_id is not None and other_id.get() == annotations["identifier"]:
                    raise ValueError("Output identifier already exists")
    prepared = [_prepare_value(node, key, raw, Cat.Annotation) for key, raw in annotations.items()]
    usage_prop = _property(node, "usages", Cat.Annotation)
    prepared.append((usage_prop, value))
    old = [(p, node.getPropertyValue(p)) for p, val in prepared]
    try:
        for prop, val in prepared:
            node.setPropertyValue(prop, val)
    except (Exception, APIException):
        for prop, val in old:
            if val is not None:
                node.setPropertyValue(prop, val)
        raise
    return {"node_id": node.getIdentifier(), "usages": _value_json(value)}


def cmd_save_package(params):
    graph = _get_graph(params)
    package = graph.getPackage()
    path = params.get("path") or package.getFilePath()
    if not path:
        raise ValueError("Unsaved package: supply an absolute .sbs path")
    path = _absolute_path(path, (".sbs",))
    same_file = _path_key(path) == _path_key(package.getFilePath())
    if os.path.exists(path) and not same_file and not params.get("overwrite", False):
        raise ValueError("Destination exists; pass overwrite=true")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if same_file:
        _manager().savePackage(package)
    else:
        _manager().savePackageAs(package, path)
    return {"saved": path, **_graph_info(graph)}


def cmd_export_textures(params):
    graph = _get_graph(params)
    if not isinstance(graph, SDSBSCompGraph):
        raise ValueError("Only compositing graph outputs can be exported")
    output_dir = _absolute_path(params.get("output_dir", os.path.join(os.path.expanduser("~"), "Desktop", "SD_Export")))
    fmt = str(params.get("format", "png")).lower()
    if fmt not in ("png", "exr", "tga", "bmp", "tif", "tiff", "jpg", "jpeg"):
        raise ValueError("Unsupported image format")
    resolution, prop, old_value, old_inheritance = params.get("resolution"), None, None, None
    if resolution is not None:
        resolution = _resolution(resolution)
        prop = _property(graph, "$outputsize", Cat.Input)
        old_value, old_inheritance = graph.getPropertyValue(prop), graph.getPropertyInheritanceMethod(prop)
    exported, skipped, errors = [], [], []
    os.makedirs(output_dir, exist_ok=True)
    try:
        if prop is not None:
            _set_properties(graph, {"$outputsize": [resolution, resolution]})
            graph.setPropertyInheritanceMethod(prop, Inheritance.Absolute)
        graph.compute()
        for index, node in enumerate(graph.getOutputNodes()):
            identifier = node.getAnnotationPropertyValueFromId("identifier")
            label = identifier.get() if identifier is not None else "output_{}".format(index)
            safe_label = re.sub(r"[^\w.-]+", "_", str(label)).strip(" .") or "output_{}".format(index)
            for output_index, output in enumerate(node.getProperties(Cat.Output)):
                value = node.getPropertyValue(output)
                texture = value.get() if value is not None and hasattr(value, "get") else None
                if texture is None:
                    skipped.append({"node_id": node.getIdentifier(), "property": output.getId()})
                    continue
                filename = "{}_{}_{}_{}.{}".format(graph.getIdentifier(), safe_label, index, output_index, fmt)
                path = os.path.join(output_dir, filename)
                if os.path.exists(path) and not params.get("overwrite", False):
                    errors.append({"file": path, "error": "File exists; pass overwrite=true"})
                    continue
                try:
                    texture.save(path)
                    exported.append(filename)
                except (Exception, APIException) as error:
                    errors.append({"file": path, "error": str(error)})
    finally:
        if prop is not None:
            if old_value is not None:
                graph.setPropertyValue(prop, old_value)
            graph.setPropertyInheritanceMethod(prop, old_inheritance)
    return {"message": "Export completed" if not errors else "Export completed with errors",
            "graph": graph.getIdentifier(), "output_dir": output_dir, "format": fmt,
            "files": exported, "skipped": skipped, "errors": errors,
            "success": bool(exported) and not errors, "resolution": resolution}


def cmd_add_blend_node(params):
    mode = str(params.get("blending_mode", "copy")).lower()
    graph = _get_graph({k: v for k, v in params.items() if k != "package_path"})
    definition = next((d for d in graph.getNodeDefinitions()
                       if d.getId() == "sbs::compositing::blend"), None)
    if definition is None:
        raise ValueError("Atomic Blend is unavailable in this graph")
    prop = _property(definition, "blendingmode", Cat.Input)
    enum_type = next((t for t in prop.getTypes() if hasattr(t, "getEnumerators")), None)
    if enum_type is None:
        raise ValueError("Designer did not expose the Blend mode enumeration")
    available = [p.getId() for p in enum_type.getEnumerators()]
    requested = BLEND_MODE_ALIASES.get(mode, mode)
    matching = [identifier for identifier in available if identifier.casefold() == requested]
    if not matching:
        raise ValueError("Unsupported atomic Blend mode {!r}; available modes: {}".format(mode, available))
    opacity = _checked_scalar("Float", params.get("opacity", 1.0))
    if not 0 <= opacity <= 1:
        raise ValueError("opacity must be between 0 and 1")
    args = dict(params)
    args.update(definition_id="sbs::compositing::blend", properties={"blendingmode": matching[0], "opacitymult": opacity})
    result = cmd_create_node(args)
    result.update(message="Blend node created", blending_mode=mode, opacity=opacity)
    return result


# Explicit registry: command names never select arbitrary attributes or imports.
COMMANDS = {
    "ping": (cmd_ping, "Connection and graph status", {}),
    "list_graphs": (cmd_list_graphs, "List loaded graphs and package IDs", {"package_uid": "optional filter"}),
    "create_graph": (cmd_create_graph, "Create a compositing graph; defaults to independent new package", {"identifier": "required", "label": "optional", "resolution": "optional log2 1..14", "open": "default false", "package_uid": "optional existing package"}),
    "list_nodes": (cmd_list_nodes, "List nodes in selected graph", {}),
    "get_node": (cmd_get_node, "Inspect a node and its actual properties", {"node_id": "required"}),
    "list_node_definitions": (cmd_list_node_definitions, "Search atomic definitions in this graph type", {"query": "optional", "offset": "default 0", "limit": "default 100; max 1000"}),
    "get_node_definition": (cmd_get_node_definition, "Inspect atomic definition ports/defaults/types/enums", {"definition_id": "required"}),
    "list_package_resources": (cmd_list_package_resources, "Load library package and inspect resources", {"package_path": "absolute .sbs/.sbsar path", "query": "optional", "offset": "default 0", "limit": "default 100"}),
    "create_node": (cmd_create_node, "Create atomic node or library instance; rollback on failure", {"definition_id": "atomic ID, OR package_path + resource_id", "package_path": "source library absolute path", "resource_id": "library identifier/path/URL", "position": "[x,y]", "properties": "input ID to JSON value", "annotations": "annotation ID to JSON value"}),
    "get_node_properties": (cmd_get_node_properties, "Inspect typed properties; omit node_id for graph", {"node_id": "optional", "category": "input/output/annotation; default all"}),
    "set_node_property": (cmd_set_node_property, "Set one typed property; omit node_id for graph", {"node_id": "optional", "property_id": "required", "value": "scalar/vector/enum ID/array/struct", "category": "default input"}),
    "set_node_properties": (cmd_set_node_properties, "Set multiple typed properties with rollback", {"node_id": "optional", "properties": "object of ID to value", "category": "default input"}),
    "list_connections": (cmd_list_connections, "List connections; node_id filters incoming connections", {"node_id": "optional"}),
    "connect_nodes": (cmd_connect_nodes, "Connect explicit output and input ports", {"source_node_id": "required", "source_property": "output ID", "target_node_id": "required", "target_property": "input ID", "replace": "default false"}),
    "disconnect_node_property": (cmd_disconnect_node_property, "Disconnect selected port connections", {"node_id": "required", "property_id": "required", "category": "default input", "other_node_id": "optional filter"}),
    "move_node": (cmd_move_node, "Move a node", {"node_id": "required", "position": "[x,y]"}),
    "delete_node": (cmd_delete_node, "Delete selected node", {"node_id": "required"}),
    "set_output_usage": (cmd_set_output_usage, "Set output usage, color space, identifier and label", {"node_id": "Output node ID", "usage": "baseColor/normal/roughness/metallic/height/ambientOcclusion/etc", "usages": "optional array of name/components/color_space objects", "identifier": "optional", "label": "optional", "components": "R/G/B/A/RGB/RGBA", "color_space": "Linear/sRGB/etc"}),
    "save_package": (cmd_save_package, "Save graph's .sbs package", {"path": "absolute .sbs path; required for new package", "overwrite": "default false for another existing file"}),
    "export_textures": (cmd_export_textures, "Compute/export actual outputs; temporary resolution override", {"output_dir": "absolute directory", "format": "png/exr/tga/bmp/tif/tiff/jpg/jpeg", "resolution": "optional log2 1..14", "overwrite": "default false"}),
    "add_blend_node": (cmd_add_blend_node, "Compatibility: create Blend node", {"blending_mode": "default copy", "opacity": "0..1; default 1"}),
}


class CommandRegistry:
    def __init__(self):
        self._commands = {name: {"func": item[0], "description": item[1], "params": item[2]}
                          for name, item in COMMANDS.items()}

    def execute(self, command, params):
        if threading.current_thread() is not threading.main_thread():
            raise RuntimeError("Designer commands must run on the application main thread")
        if command not in self._commands:
            raise ValueError("Unknown command {!r}; available: {}".format(command, ", ".join(self._commands)))
        if not isinstance(params, dict):
            raise ValueError("params must be a JSON object")
        return self._commands[command]["func"](params)

    def list_commands(self):
        result = {}
        for name, info in self._commands.items():
            params = dict(info["params"])
            if name not in ("list_graphs", "create_graph", "list_package_resources"):
                params.update(graph_id="optional; defaults to active graph", package_uid="optional; disambiguates graph_id")
            result[name] = {"description": info["description"], "params": params}
        return result
