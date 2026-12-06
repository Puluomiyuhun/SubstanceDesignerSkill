# Substance Designer Skill — 增强版

基于 [Puluomiyuhun/SubstanceDesignerSkill](https://github.com/Puluomiyuhun/SubstanceDesignerSkill) 扩展，安装基线为 `b35921486a3ce355dcef2cf995b0907752cca87e`。增加 Designer 14 / PySide6 桥接、本机节点检索、通用属性编辑、连接、保存及贴图导出。完整工作流见 [SKILL.md](SKILL.md)。

在 Windows 的 Designer 14.0.2、内置 Python 3.11、PySide6 环境中，已实测 29 个原子节点和 501 个库合成图节点的创建、属性查询与删除。颜色、渐变数组、Blend 枚举、失败写入保护、连线和断线、节点移动、输出 usage、PNG 导出及 `.sbs` 保存也已通过验证，详见 [验证记录](references/validation.md)。

节点目录来自本机 499 个 `.sbs` 文件，收录 501 个合成图、169 个函数图及 4,615 个参数条目，支持中英文搜索。合成图的接口测试不等于逐个渲染测试；函数图目前只提供资源索引。选型说明见 [节点指南](references/node-catalog-guide.md)，完整列表见 [节点速查](references/node-reference.md)。

安装 skill 后，将 `sd_plugin/claude_bridge` 复制到 Designer 用户插件目录，或用 `scripts/install_bridge.py --backup-dir <备份目录>` 安装。在 **Tools > Plugin Manager** 加载插件，再用 `scripts/sd_bridge.py` 执行 `health`、`ping`、`commands`。插件版本为 `2.0.0`；安装、认证及排查步骤见 [Bridge API](references/bridge-api.md)。

需要让另一个 AI 接手时，将完整 skill 目录及其路径交给它，并使用 [AI 交接说明](references/ai-handoff.md) 中的提示词。接手 AI 应先读取 `SKILL.md`、查询实时连接和目标图，再按用户需求编辑；无需继承之前的聊天记录。

本包只包含节点接口元数据，不附带 Adobe 节点实现。运行时使用本机已安装的 Designer 资源；其他版本或安装路径需重新确认。用 `scripts/build_node_catalog.py <安装目录/resources/packages>` 重建索引，用 `scripts/search_nodes.py <关键词> --details` 查看端口与参数概要。
