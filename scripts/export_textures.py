"""
导出当前 Graph 的所有输出通道为图片文件。
在 Substance Designer 的 Python 编辑器中运行此脚本。

可修改下方参数：
- OUTPUT_DIR: 导出目录路径
- FORMAT: 图片格式 (png, exr, tga, bmp)
- RESOLUTION: 分辨率 log2 值 (None = 使用 Graph 当前分辨率)
              9=512, 10=1024, 11=2048, 12=4096
"""

import os
import sd
from sd.api.sdapplication import SDApplication
from sd.api.sdproperty import SDPropertyCategory
from sd.api.sdtexture import SDTexture
from sd.api.sdvalueint2 import SDValueInt2

# ============ 参数配置 ============
OUTPUT_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "SD_Export")
FORMAT = "png"          # 可选: png, exr, tga, bmp
RESOLUTION = None       # None = 使用 Graph 当前值; 或填 9/10/11/12
# ==================================

# 格式对应的文件扩展名
FORMAT_MAP = {
    "png": ".png",
    "exr": ".exr",
    "tga": ".tga",
    "bmp": ".bmp",
}


def export_textures():
    # 获取当前 Graph
    app = SDApplication.getApplication()
    ui_mgr = app.getUIMgr()
    graph = ui_mgr.getCurrentGraph()

    if graph is None:
        print("[错误] 没有打开的 Graph，请先打开一个 Graph。")
        return

    graph_id = graph.getIdentifier()
    print(f"当前 Graph: {graph_id}")

    # 确定分辨率
    if RESOLUTION is not None:
        res_log2 = RESOLUTION
    else:
        # 读取 Graph 当前输出分辨率
        size_prop = graph.getPropertyFromId("$outputsize", SDPropertyCategory.Input)
        if size_prop:
            size_val = graph.getPropertyValue(size_prop)
            res_log2 = size_val.get().x  # 取宽度的 log2 值
        else:
            res_log2 = 10  # 默认 1024

    res_px = 2 ** res_log2
    print(f"导出分辨率: {res_px}x{res_px}")

    # 创建输出目录
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"导出目录: {OUTPUT_DIR}")

    # 获取格式扩展名
    ext = FORMAT_MAP.get(FORMAT.lower(), ".png")
    print(f"导出格式: {FORMAT.upper()}")

    # 计算所有节点以确保输出是最新的
    graph.compute()

    # 遍历所有输出属性
    output_props = graph.getProperties(SDPropertyCategory.Output)
    export_count = 0

    for prop in output_props:
        output_id = prop.getId()
        output_label = prop.getLabel() or output_id

        # 获取输出纹理
        value = graph.getPropertyValue(prop)
        if value is None:
            print(f"  [跳过] {output_label}: 无数据")
            continue

        texture = value.get()
        if not isinstance(texture, SDTexture):
            print(f"  [跳过] {output_label}: 非纹理类型")
            continue

        # 构建文件名: GraphID_通道名.格式
        filename = f"{graph_id}_{output_id}{ext}"
        filepath = os.path.join(OUTPUT_DIR, filename)

        # 保存纹理
        texture.save(filepath)
        export_count += 1
        print(f"  [导出] {output_label} -> {filename}")

    print(f"\n[完成] 共导出 {export_count} 张贴图到: {OUTPUT_DIR}")


# 执行
export_textures()
