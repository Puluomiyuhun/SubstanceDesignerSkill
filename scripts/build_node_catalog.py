#!/usr/bin/env python3
"""Build metadata-only node indexes from an installed Designer package library.

Python 3.8+, standard library only. No Designer process or graph modification.
Do not copy graph implementations, icons, descriptions or embedded resources.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


TYPE_NAMES = {
    "1": "color", "2": "grayscale", "4": "bool", "16": "int",
    "32": "int2", "64": "int3", "128": "int4", "256": "float",
    "512": "float2", "1024": "float3", "2048": "float4", "16384": "string",
}
# Search vocabulary, not official Adobe labels. It does not invent resource IDs.
SEARCH_ALIASES = {
    "noise": ["噪声", "噪波"], "perlin": ["柏林", "佩林"],
    "simplex": ["单纯形"], "fractal": ["分形"], "gaussian": ["高斯"],
    "white noise": ["白噪声"], "gradient": ["渐变"], "linear": ["线性"],
    "radial": ["径向"], "shape": ["形状"], "polygon": ["多边形"],
    "brick": ["砖", "砖墙"], "tile": ["平铺", "瓷砖"],
    "sampler": ["采样器"], "scatter": ["散布"], "splatter": ["散布", "飞溅"],
    "cells": ["细胞"], "voronoi": ["泰森", "沃罗诺伊"],
    "cloud": ["云"], "spots": ["斑点"], "grunge": ["污渍", "做旧"],
    "scratch": ["划痕"], "dirt": ["污垢"], "dust": ["灰尘"],
    "rust": ["锈", "锈蚀"], "moisture": ["水渍"], "leak": ["流痕"],
    "blend": ["混合"], "normal": ["法线"], "height": ["高度"],
    "ambient occlusion": ["环境光遮蔽", "AO"], "curvature": ["曲率"],
    "roughness": ["粗糙度"], "metallic": ["金属度"],
    "base color": ["基础色", "底色"], "albedo": ["反照率"],
    "blur": ["模糊"], "slope": ["斜率"], "warp": ["扭曲"],
    "directional": ["方向"], "non uniform": ["非均匀"],
    "histogram": ["直方图"], "levels": ["色阶"], "contrast": ["对比度"],
    "invert": ["反相"], "threshold": ["阈值"], "quantize": ["量化"],
    "edge": ["边缘"], "distance": ["距离"], "bevel": ["倒角"],
    "flood fill": ["洪泛填充", "区域填充"], "random": ["随机"],
    "color": ["颜色", "彩色"], "grayscale": ["灰度"], "colour": ["颜色"],
    "transform": ["变换"], "rotate": ["旋转"], "mirror": ["镜像"],
    "symmetry": ["对称"], "scale": ["缩放"], "crop": ["裁切"],
    "polar": ["极坐标"], "cartesian": ["笛卡尔坐标"],
    "triplanar": ["三平面"], "projection": ["投射", "投影"],
    "position": ["位置"], "mesh": ["网格"], "mask": ["蒙版", "遮罩"],
    "weather": ["风化"], "material": ["材质"], "water": ["水"],
    "concrete": ["混凝土"], "wood": ["木材"], "metal": ["金属"],
    "fabric": ["织物", "布料"], "leather": ["皮革"], "paper": ["纸"],
    "ground": ["地面"], "stone": ["石材"], "marble": ["大理石"],
    "pavement": ["路面"], "weave": ["编织"], "spline": ["样条"],
    "path": ["路径"], "curve": ["曲线"], "boolean": ["布尔"],
    "erosion": ["侵蚀"], "dilation": ["膨胀"], "emboss": ["浮雕"],
    "sharpen": ["锐化"], "vector": ["向量"], "angle": ["角度"],
    "rotation": ["旋转"], "length": ["长度"], "normalize": ["归一化"],
}


def value(element, path, default=""):
    child = element.find(path)
    return child.get("v", default) if child is not None else default


def walk_resources(content, prefix=""):
    if content is None:
        return
    for child in content:
        identifier = value(child, "identifier")
        if child.tag in ("group", "folder"):
            yield from walk_resources(child.find("content"), prefix + identifier + "/")
        elif child.tag in ("graph", "function"):
            yield child, prefix + identifier


def parse_constant(container):
    if container is None or len(container) == 0:
        return None, None
    constant = container[0]
    raw = constant.get("v")
    if raw is None:
        return None, constant.tag
    try:
        if "Bool" in constant.tag:
            parsed = raw.strip() in ("1", "true", "True")
        elif "Int" in constant.tag:
            values = [int(x) for x in raw.split()]
            parsed = values[0] if len(values) == 1 else values
        elif "Float" in constant.tag:
            values = [float(x) for x in raw.split()]
            parsed = values[0] if len(values) == 1 else values
        else:
            parsed = raw
    except ValueError:
        parsed = raw
    return parsed, constant.tag


def read_parameter(element):
    identifier = value(element, "identifier")
    code = value(element, "type")
    default, default_type = parse_constant(element.find("defaultValue"))
    options = {
        value(option, "name"): value(option, "value")
        for option in element.findall("defaultWidget/options/option")
    }
    result = {
        "id": identifier,
        "label": value(element, "attributes/label", identifier),
        "type_code": code,
        "type": TYPE_NAMES.get(code, "unknown"),
        "connectable": value(element, "isConnectable") == "1",
        "default": default,
    }
    if default_type:
        result["default_type"] = default_type
    for key, path in (("widget", "defaultWidget/name"), ("visible_if", "visibleIf"),
                      ("group", "attributes/group")):
        item = value(element, path)
        if item:
            result[key] = item
    kept = {key: options[key] for key in
            ("min", "max", "step", "clamp", "parameters", "valueInterpretation")
            if key in options}
    if kept:
        result["widget_options"] = kept
    # dropdownlist serializes initial selection, then value/label pairs.
    enum_raw = options.get("parameters", "").split(";")
    if result.get("widget") == "dropdownlist" and len(enum_raw) >= 3 and len(enum_raw) % 2 == 1:
        pairs = []
        for index in range(1, len(enum_raw), 2):
            try:
                enum_value = int(enum_raw[index])
            except ValueError:
                enum_value = enum_raw[index]
            pairs.append({"value": enum_value, "label": enum_raw[index + 1]})
        result["enum"] = pairs
    return result


def read_output(element):
    identifier = value(element, "identifier")
    code = value(element, "channels")
    output = {"id": identifier, "label": value(element, "attributes/label", identifier),
              "type_code": code, "type": TYPE_NAMES.get(code, "unspecified")}
    usage = []
    for entry in element.findall("usages/usage"):
        name = value(entry, "name")
        if name:
            usage.append(name)
    if usage:
        output["usages"] = usage
    condition = value(element, "visibleIf")
    if condition:
        output["visible_if"] = condition
    return output


def aliases_for(node):
    searchable = " ".join(str(node.get(key, "")) for key in
                          ("resource_id", "label", "category", "tags")).lower().replace("_", " ").replace("-", " ")
    return sorted({alias for keyword, aliases in SEARCH_ALIASES.items()
                   if keyword in searchable for alias in aliases})


def scan_library(packages_root, include_hidden=False):
    root = Path(packages_root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError("Package directory does not exist: {}".format(root))
    files = sorted(root.rglob("*.sbs"), key=lambda p: p.as_posix().lower())
    if not files:
        raise ValueError("No .sbs files found under: {}".format(root))
    nodes, errors = [], []
    counts = Counter()
    formats = Counter()
    for file in files:
        relative = file.relative_to(root).as_posix()
        try:
            package = ET.parse(file).getroot()
            formats[value(package, "formatVersion", "unknown")] += 1
            for resource, resource_id in walk_resources(package.find("content")):
                kind = "compositing" if resource.tag == "graph" else "function"
                hidden = value(resource, "attributes/hideInLibrary") == "1"
                counts[("hidden_" if hidden else "public_") + kind + "_graphs"] += 1
                if hidden and not include_hidden:
                    continue
                params = [read_parameter(p) for p in resource.findall("paraminputs/paraminput")]
                if kind == "compositing":
                    inputs = [p for p in params if p["connectable"] or p["type_code"] in ("1", "2")]
                    parameters = [p for p in params if p["type_code"] not in ("1", "2")]
                    outputs = [read_output(p) for p in resource.findall("graphOutputs/graphoutput")]
                else:
                    inputs, parameters = params, []
                    code = value(resource, "type")
                    # A function has a return value, not a named compositing output port.
                    outputs = [{"id": None, "label": "return", "type_code": code,
                                "type": TYPE_NAMES.get(code, "unknown")}]
                node = {
                    "kind": kind, "resource_id": resource_id,
                    "identifier": value(resource, "identifier"),
                    "package": relative, "library_url": "sbs://" + relative,
                    "label": value(resource, "attributes/label", value(resource, "identifier")),
                    "category": value(resource, "attributes/category"),
                    "tags": value(resource, "attributes/tags"),
                    "hidden": hidden, "inputs": inputs,
                    "outputs": outputs, "parameters": parameters,
                }
                graph_type = value(resource, "graphtype")
                if graph_type:
                    node["graph_type"] = graph_type
                node["search_aliases"] = aliases_for(node)
                nodes.append(node)
        except (ET.ParseError, OSError, ValueError) as exc:
            errors.append({"package": relative, "error": str(exc)})
    nodes.sort(key=lambda n: (n["kind"], n["category"].lower(), n["label"].lower(), n["package"], n["resource_id"]))
    return {
        "schema_version": 1,
        "source": {
            "packages_root": str(root),
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "method": "Installed .sbs XML metadata; hideInLibrary=1 excluded unless requested",
            "includes_hidden": include_hidden,
            "format_versions": dict(sorted(formats.items())),
        },
        "stats": {
            "files_scanned": len(files), "indexed_nodes": len(nodes),
            **dict(sorted(counts.items())),
            "hidden_graphs_skipped": 0 if include_hidden else counts["hidden_compositing_graphs"] + counts["hidden_function_graphs"],
            "parse_errors": len(errors),
            "input_ports": sum(len(n["inputs"]) for n in nodes),
            "output_ports_or_returns": sum(len(n["outputs"]) for n in nodes),
            "parameter_entries": sum(len(n["parameters"]) for n in nodes),
        },
        "errors": errors, "nodes": nodes,
    }


def md_escape(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def render_reference(catalog):
    stats = catalog["stats"]
    lines = [
        "# Substance Designer 节点速查（本机库元数据）", "",
        "由 `scripts/build_node_catalog.py` 自动生成。详细参数与枚举见 `node-catalog.json`；检索和使用说明见 `node-catalog-guide.md`。", "",
        "扫描 {} 个 `.sbs`，收录 {} 个合成图、{} 个函数图；隐藏实现资源跳过 {} 个，解析错误 {} 个。".format(
            stats["files_scanned"], stats.get("public_compositing_graphs", 0), stats.get("public_function_graphs", 0),
            stats["hidden_graphs_skipped"], stats["parse_errors"]), "",
        "这里的‘可见’指 XML 没有 `hideInLibrary=1`，不是逐个运行验证。显示名不能当作节点定义 ID；库节点须加载包，再按 `resource_id` 找资源。", "",
        "`package` 相对安装目录的 `resources/packages`。库 URL 是 `sbs://` 加该相对路径。`resource_id` 保留包内 group 层次和大小写。", "",
        "原子节点不属于此 `.sbs` 索引；应从运行中 Designer 的定义列表查询。函数图用于函数上下文，不可直接作为合成图实例。", "",
    ]
    for kind, heading in (("compositing", "合成图节点"), ("function", "函数图资源")):
        lines.extend(["## " + heading, ""])
        groups = {}
        for node in catalog["nodes"]:
            if node["kind"] == kind:
                groups.setdefault(node["category"] or "未标注分类", []).append(node)
        for category in sorted(groups, key=str.lower):
            lines.extend(["### " + category.rstrip(), "", "| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |", "|---|---|---|---|"])
            for node in groups[category]:
                counts = "{} / {} / {}".format(len(node["inputs"]), len(node["outputs"]), len(node["parameters"]))
                label = node["label"] + ("（隐藏）" if node["hidden"] else "")
                lines.append("| {} | `{}` | `{}` | {} |".format(md_escape(label), md_escape(node["package"]), md_escape(node["resource_id"]), counts))
            lines.append("")
    return "\n".join(lines)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    home = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packages_root", help="Designer resources/packages directory")
    parser.add_argument("--output", type=Path, default=home / "references/node-catalog.json")
    parser.add_argument("--reference", type=Path, default=home / "references/node-reference.md")
    parser.add_argument("--include-hidden", action="store_true", help="Include internal library-hidden graphs (advanced)")
    args = parser.parse_args()
    try:
        catalog = scan_library(args.packages_root, args.include_hidden)
    except ValueError as exc:
        parser.error(str(exc))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.reference.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.reference.write_text(render_reference(catalog), encoding="utf-8")
    print(json.dumps({"catalog": str(args.output), "reference": str(args.reference), "stats": catalog["stats"], "errors": catalog["errors"]}, ensure_ascii=False, indent=2))
    return 1 if catalog["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
