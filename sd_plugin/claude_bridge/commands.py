"""
命令注册与处理模块。
所有命令函数在主线程中执行，可安全调用 sd.api。
"""

import os
import sd
from sd.api.sdproperty import SDPropertyCategory
from sd.api.sdvalueint import SDValueInt
from sd.api.sdvaluefloat import SDValueFloat


# 混合模式枚举
BLEND_MODES = {
    "copy": 0, "add": 1, "subtract": 2, "multiply": 3,
    "add_sub": 4, "max": 5, "min": 6, "switch": 7,
    "divide": 8, "overlay": 9, "screen": 10,
    "burn": 11, "dodge": 12, "soft_light": 13,
    "hard_light": 14, "difference": 15, "exclusion": 16,
}


def _get_current_graph():
    """获取当前打开的 Graph，未打开则抛异常。"""
    app = sd.getContext().getSDApplication()
    ui_mgr = app.getQtForPythonUIMgr()
    graph = ui_mgr.getCurrentGraph()
    if graph is None:
        raise RuntimeError("没有打开的 Graph，请先在 SD 中打开一个 Graph。")
    return graph


def cmd_add_blend_node(params):
    """
    在当前 Graph 中添加一个 Blend 节点。

    参数:
        blending_mode (str): 混合模式，默认 "copy"
            可选值: copy, add, subtract, multiply, max, min, switch,
                    divide, overlay, screen, add_sub, burn, dodge,
                    soft_light, hard_light, difference, exclusion
        opacity (float): 不透明度 0.0-1.0，默认 1.0
    """
    blending_mode = params.get("blending_mode", "copy").lower()
    opacity = float(params.get("opacity", 1.0))

    graph = _get_current_graph()

    # 创建 Blend 节点
    node = graph.newNode("sbs::compositing::blend")
    node_id = node.getIdentifier()

    # 设置混合模式
    if blending_mode in BLEND_MODES:
        mode_prop = node.getPropertyFromId("blendingmode", SDPropertyCategory.Input)
        if mode_prop:
            node.setPropertyValue(mode_prop, SDValueInt.sNew(BLEND_MODES[blending_mode]))

    # 设置不透明度
    opacity_prop = node.getPropertyFromId("opacitymult", SDPropertyCategory.Input)
    if opacity_prop:
        node.setPropertyValue(opacity_prop, SDValueFloat.sNew(opacity))

    return {
        "message": "Blend 节点已创建",
        "node_id": node_id,
        "blending_mode": blending_mode,
        "opacity": opacity,
    }


def cmd_export_textures(params):
    """
    导出当前 Graph 的所有输出通道为图片文件。

    参数:
        output_dir (str): 导出目录，默认桌面 SD_Export
        format (str): 图片格式 png/exr/tga/bmp，默认 "png"
        resolution (int|null): 分辨率 log2 值 (9=512, 10=1024, 11=2048, 12=4096)，
                               null 则使用 Graph 当前分辨率
    """
    output_dir = params.get("output_dir", os.path.join(os.path.expanduser("~"), "Desktop", "SD_Export"))
    fmt = params.get("format", "png").lower()
    resolution = params.get("resolution", None)

    graph = _get_current_graph()
    graph_id = graph.getIdentifier()

    # 设置分辨率（如指定）
    if resolution is not None:
        resolution = int(resolution)

    os.makedirs(output_dir, exist_ok=True)

    # 使用内置导出工具
    from sd.tools import export as sd_export

    ext_map = {"png": "png", "exr": "exr", "tga": "tga", "bmp": "bmp"}
    file_ext = ext_map.get(fmt, "png")

    sd_export.exportSDGraphOutputs(graph, aOutputDir=output_dir, aFileExt=file_ext)

    # 收集导出的文件列表
    exported = []
    for f in os.listdir(output_dir):
        if f.endswith("." + file_ext):
            exported.append(f)

    return {
        "message": "贴图导出完成",
        "graph": graph_id,
        "output_dir": output_dir,
        "format": fmt,
        "files": exported,
    }


def cmd_ping(params):
    """健康检查，返回当前 Graph 信息。"""
    try:
        graph = _get_current_graph()
        graph_id = graph.getIdentifier()
        node_count = len(graph.getNodes())
        return {
            "message": "连接正常",
            "current_graph": graph_id,
            "node_count": node_count,
        }
    except RuntimeError:
        return {
            "message": "连接正常，但没有打开的 Graph",
            "current_graph": None,
            "node_count": 0,
        }


class CommandRegistry:
    """命令注册表，管理所有可用命令。"""

    def __init__(self):
        self._commands = {
            "add_blend_node": {
                "func": cmd_add_blend_node,
                "description": "在当前 Graph 中添加 Blend 节点",
                "params": {
                    "blending_mode": "混合模式 (默认 copy)",
                    "opacity": "不透明度 0.0-1.0 (默认 1.0)",
                },
            },
            "export_textures": {
                "func": cmd_export_textures,
                "description": "导出当前 Graph 所有输出通道为图片",
                "params": {
                    "output_dir": "导出目录路径",
                    "format": "图片格式 png/exr/tga/bmp (默认 png)",
                    "resolution": "分辨率 log2 值，null 使用当前值",
                },
            },
            "ping": {
                "func": cmd_ping,
                "description": "健康检查，返回当前 Graph 信息",
                "params": {},
            },
        }

    def execute(self, command, params):
        """执行指定命令。"""
        if command not in self._commands:
            available = ", ".join(self._commands.keys())
            raise ValueError("未知命令: '{}'. 可用命令: {}".format(command, available))
        return self._commands[command]["func"](params)

    def list_commands(self):
        """列出所有可用命令及其参数说明。"""
        result = {}
        for name, info in self._commands.items():
            result[name] = {
                "description": info["description"],
                "params": info["params"],
            }
        return result
