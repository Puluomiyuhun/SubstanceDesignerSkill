# 让另一个 AI 接手

这套 skill 不依赖之前的聊天记录。接手 AI 需要读取本仓库的文件，并能在运行 Designer 的电脑上执行 Python。只有云端聊天或文件上传能力时，可以读取接口并生成脚本；实际操作仍需要本机执行工具。

## 可复制的交接提示词

将 `<skill目录>` 替换为实际安装或解压目录，再把下面的内容发给接手 AI：

```text
请使用 <skill目录> 中的 Substance Designer skill 接手本机 Designer。

先读取 SKILL.md，以及 references/bridge-api.md、references/node-catalog-guide.md、references/validation.md。
使用 scripts/sd_bridge.py 连接 Designer，不要在系统 Python 中 import sd。
先执行 health、ping、commands、list_graphs，确认可用接口和当前图；交接本身不要求修改材质。

根据我的具体材质需求操作时，明确传 graph_id 和 package_uid。
原子节点先查 list_node_definitions；库节点先用 scripts/search_nodes.py 检索。
参数、类型、枚举和端口以 get_node_properties 的运行时结果为准，不要根据显示名猜 ID。
复杂参数写入 UTF-8 JSON 文件，再用 --params-file 调用客户端。

保护已有未保存内容；新能力测试使用独立图。
写操作超时后先查询实际状态，不要盲目重发创建操作。
不要全库实例化后批量卸载，也不要为恢复连接强制退出 Designer。
session.json 的认证由客户端自动处理，不要输出或分享 token。

先报告连接状态和目标图，再执行我授权的具体材质工作。
```

## 同机接手检查

以下为 Windows PowerShell 示例。`$skillDir` 应指向含 `SKILL.md` 的目录；其他 AI 不要求使用 Codex 的安装位置。

```powershell
$skillDir = Join-Path $env:USERPROFILE '.codex\skills\substance-designer'
if ($env:CODEX_HOME) {
    $skillDir = Join-Path $env:CODEX_HOME 'skills\substance-designer'
}
$bridgeClient = Join-Path $skillDir 'scripts\sd_bridge.py'

python -X utf8 $bridgeClient health
python -X utf8 $bridgeClient ping
python -X utf8 $bridgeClient commands
python -X utf8 $bridgeClient list_graphs

python -X utf8 (Join-Path $skillDir 'scripts\search_nodes.py') '洪泛填充' --details
python -X utf8 (Join-Path $skillDir 'scripts\search_nodes.py') tile_sampler --json
```

桥接默认在 `127.0.0.1:58900`，当前插件版本为 `2.0.0`。客户端读取本机插件的 `session.json`；无需把凭据放进提示词。文档目录迁移时用 `--session` 指定实际文件。连接失败、首次插件注册和重载步骤见 [Bridge API](bridge-api.md)。旧的独立 `sd14_designer_mcp` 不会自动获得此桥接的增强命令。

## 接手时的能力边界

- 29 种原子节点和 501 个合成库节点通过了创建、属性查询与删除验证；未逐个验证材质计算或视觉效果。
- 169 个函数图条目仅为索引。不能直接当成合成图节点创建，也不代表支持任意 Pixel Processor / FX-Map 内部图编辑。
- `create_node` 的 `package_path` 是源库路径；目标图通过 `graph_id` 和 `package_uid` 指定。
- 分辨率使用 log2，并受继承模式影响。保存、导出后检查实际文件，以及返回的 `success`、`errors` 和 `skipped`。
- SD14 原生批量卸载曾导致长时间无响应；当前桥接不提供 `close_package`，也不自动卸载库资源。

## 换电脑或 Designer 版本

提供完整仓库或增强版压缩包，按 [Bridge API](bridge-api.md) 安装插件。目标电脑需要自己的 Designer 安装；仓库只包含接口元数据，不附带 Adobe 节点实现或认证会话。

内置索引是 Designer 14.0.2 的本机快照。库路径或版本变化后运行 `scripts/build_node_catalog.py <实际安装目录/resources/packages>` 重建索引，并重新查询运行时定义、参数和枚举。不要沿用另一台电脑的图 ID、节点 ID 或包路径。
