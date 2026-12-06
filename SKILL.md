---
name: substance-designer
description: 在 Adobe Substance 3D Designer 中查询真实节点、创建和连接原子或库实例节点、设置类型化参数、编辑程序化 PBR 材质图，以及保存 .sbs 和导出贴图。用于 Designer 节点图和 Python API 工作流，不用于 Substance Painter。
---

# Substance Designer

使用本机 `claude_bridge` 插件与正在运行的 Designer 通信。优先运行本 skill 的 Python 客户端；Designer 的 `sd` 模块只能在 Designer 内执行。此版本基于 Puluomiyuhun/SubstanceDesignerSkill 扩展，已针对 Designer 14.0.2 / Python 3.11 / PySide6 适配。

首次交接给另一个 AI 或迁移电脑时，使用 [AI 交接说明](references/ai-handoff.md) 中的提示词与连接检查。

## 连接

以本文件目录为 `<skill>`，系统 Python 为 `python`：

```powershell
python "<skill>/scripts/sd_bridge.py" health
python "<skill>/scripts/sd_bridge.py" ping
python "<skill>/scripts/sd_bridge.py" commands
```

端口默认 `127.0.0.1:58900`。客户端自动读取用户 Documents 下插件的 `session.json`，只用于本机认证，不打印或分享其中的 token。更改用户文档位置时用 `--session` 指定真实路径。请求参数复杂时写 UTF-8 JSON 临时文件并用 `--params-file`，避免 PowerShell 引号或 `$outputsize` 被展开。

连接失败时读 [bridge-api.md](references/bridge-api.md) 的安装排查。使用 Tools > Plugin Manager 加载/重载插件；用户有未保存工作时不要自行强制退出 Designer。存量 `sd14_designer_mcp` 可以共存，但不会自动获得本 skill 新增的命令。

## 节点选择

先区分原子定义、库图实例、函数图，不能从显示名称猜 `sbs::compositing::*` ID。

- 原子节点：`list_node_definitions` 从目标图的运行时返回真实 definition_id。当前 14.0.2 的 29 种定义及参数快照在 [atomic-node-catalog.json](references/atomic-node-catalog.json)，换版本后重新查询。
- 库节点：先用 `scripts/search_nodes.py` 检索本机提取的 [node-catalog.json](references/node-catalog.json)。检索命令与字段说明见 [node-catalog-guide.md](references/node-catalog-guide.md)。用实际 package 路径和 resource_id 创建实例；必要时用 `list_package_resources` 核对。
- 常见效果的选型与中文关键词见 [node-catalog-guide.md](references/node-catalog-guide.md)，完整节点名称表见 [node-reference.md](references/node-reference.md)。Noise、Tile Sampler、Flood Fill、Slope Blur、Normal 等优先按类别检索，再选本机存在的节点。搜索结果是候选，必须确认显示名称与作用，例如 AO Cancellation 不是生成 AO，Normal to Height 也不是 Height to Normal。
- 函数图只能用于兼容的函数图上下文；索引中标为 function 的条目不能直接当 compositing 节点创建。Pixel Processor / FX-Map 的内部子图不因创建外层节点就自动完成。
- 版本更新或库路径变化后重建索引，不沿用旧参数枚举值。索引记录安装时的库资源，运行时 `get_node_properties` 是最终依据。

## 编辑工作流

1. `list_graphs` 确认目标。修改时优先传明确 `graph_id`，同名图还需 `package_uid`。未指定目标只使用 active graph；不要假定 UI 当前图未改变。
2. 对未知节点先查询定义或库资源；`create_node` 支持原子 `definition_id`，或实例 `package_path + resource_id`。
3. `get_node_properties` 查询真实输入/输出端口、支持的类型、默认值及枚举。Input 同时包含参数和可连线端口，以 `connectable` 区分。使用实际端口 ID 连线。
4. `set_node_property` 用 JSON 数字/布尔/字符串/向量/数组/结构设置参数，尊重类型和只读属性。颜色、灰度、法线、PBR 通道应按节点实际类型匹配。
5. 按源输出 → 目标输入连接，保留用户指定的现有连接。大批量操作分批并验证结果；执行超时后先查询实际图状态，不能盲目重发创建操作。
6. 按需要建立输出 usage、计算与导出。保存明确的 `.sbs` 目标；覆盖已有文件必须符合用户请求，脚本默认拒绝覆盖。

新增能力验证用独立测试包/图，不把演示节点加进用户现有材质。不要执行全库实例化后批量卸载；SD14 原生卸载在本次测试中出现过无响应，最终桥接已移除关闭包接口。保存和导出后检查实际文件与结果。节点目录表示可发现的资源，不代表每个节点都已经通过计算验证。

完整命令参数通过 `commands` 查询；操作示例见 [bridge-api.md](references/bridge-api.md)，本机验证范围见 [validation.md](references/validation.md)。

## 材质要点

Height、Roughness、Metallic、AO 通常用线性灰度；Normal 用线性 RGB，明确 DirectX/OpenGL 约定。Base Color 按输出约定设置 sRGB。分辨率为 log2 的二维向量，并检查继承模式；仅填 `[9,9]` 不保证绝对 512。先用较低分辨率验证链路，最后调整交付分辨率并检查平铺。

## 来源与维护

上游仓库：<https://github.com/Puluomiyuhun/SubstanceDesignerSkill>，安装基线提交 `b35921486a3ce355dcef2cf995b0907752cca87e`。本地增强包含通用节点操作、库索引、认证客户端和 Qt6 兼容修复。查精确 API 时优先当前安装目录 `resources/python/sd/api` 和 `resources/python/tests`。参考 [Adobe nodes and properties](https://experienceleague.adobe.com/en/docs/substance-3d-designer/using/scripting/nodes-and-properties) 与 [Using threads](https://experienceleague.adobe.com/en/docs/substance-3d-designer/using/scripting/using-threads)；所有图操作必须在 Designer 主线程执行。
