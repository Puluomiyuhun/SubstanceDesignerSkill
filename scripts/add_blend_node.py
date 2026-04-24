"""
在当前 Graph 中添加一个 Blend 节点。
在 Substance Designer 的 Python 编辑器中运行此脚本。

可修改下方参数：
- BLENDING_MODE: 混合模式
- OPACITY: 不透明度 (0.0 - 1.0)
- POSITION_X / POSITION_Y: 节点在画布中的位置
"""

import sd
from sd.api.sdapplication import SDApplication
from sd.api.sdnode import SDNode
from sd.api.sdproperty import SDPropertyCategory
from sd.api.sdvaluefloat import SDValueFloat
from sd.api.sdvalueint import SDValueInt
from sd.api.sdvalueint2 import SDValueInt2

# ============ 参数配置 ============
BLENDING_MODE = "copy"  # 可选: copy, add, subtract, multiply, max, min,
                        #       switch, divide, overlay, screen, add_sub,
                        #       burn, dodge, soft_light, hard_light,
                        #       difference, exclusion
OPACITY = 1.0           # 不透明度 0.0 - 1.0
POSITION_X = 0          # 画布 X 坐标
POSITION_Y = 0          # 画布 Y 坐标
# ==================================

# 混合模式映射表
BLEND_MODES = {
    "copy": 0, "add": 1, "subtract": 2, "multiply": 3,
    "add_sub": 4, "max": 5, "min": 6, "switch": 7,
    "divide": 8, "overlay": 9, "screen": 10,
    "burn": 11, "dodge": 12, "soft_light": 13,
    "hard_light": 14, "difference": 15, "exclusion": 16,
}


def add_blend_node():
    # 获取当前打开的 Graph
    app = SDApplication.getApplication()
    ui_mgr = app.getUIMgr()
    graph = ui_mgr.getCurrentGraph()

    if graph is None:
        print("[错误] 没有打开的 Graph，请先打开一个 Graph。")
        return

    # 获取 Blend 节点定义
    # sbs::compositing::blend 是 Blend 节点的内部 ID
    pkg_mgr = app.getPackageMgr()
    blend_def = graph.getNodeDefinitionFromId("sbs::compositing::blend")

    if blend_def is None:
        print("[错误] 找不到 Blend 节点定义。")
        return

    # 创建节点
    node = graph.newNode(blend_def)
    print(f"[成功] 已创建 Blend 节点: {node.getIdentifier()}")

    # 设置画布位置
    node.setPosition(float2(POSITION_X, POSITION_Y))

    # 设置混合模式
    mode_key = BLENDING_MODE.lower()
    if mode_key in BLEND_MODES:
        mode_prop = node.getPropertyFromId("blendingmode", SDPropertyCategory.Input)
        if mode_prop:
            node.setPropertyValue(mode_prop, SDValueInt.sNew(BLEND_MODES[mode_key]))
            print(f"  混合模式: {BLENDING_MODE}")
    else:
        print(f"  [警告] 未知混合模式 '{BLENDING_MODE}'，使用默认值 Copy")

    # 设置不透明度
    opacity_prop = node.getPropertyFromId("opacity", SDPropertyCategory.Input)
    if opacity_prop:
        node.setPropertyValue(opacity_prop, SDValueFloat.sNew(OPACITY))
        print(f"  不透明度: {OPACITY}")

    print("[完成] Blend 节点已添加到当前 Graph。")


# 执行
add_blend_node()
