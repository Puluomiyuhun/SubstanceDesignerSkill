# Bridge API 与安装

## 本机安装

Skill 的 `sd_plugin/claude_bridge` 是 Designer 插件，`scripts/sd_bridge.py` 是系统 Python 客户端。插件使用 Qt 主线程执行 SDK 操作，兼容 PySide6，并保留 PySide2 导入回退。

```powershell
python "<skill>/scripts/install_bridge.py" --backup-dir "<workspace>/work/plugin-backups"
```

默认安装目录为 `%USERPROFILE%/Documents/Adobe/Adobe Substance 3D Designer/python/sduserplugins/claude_bridge`。文档目录已迁移时用 `--plugins-dir` 明确指定。安装器不会改其它插件，会先备份现有副本。首次加载时，在 **Tools > Plugin Manager > BROWSE** 选择插件目录里的 `pluginInfo.json`；仅点击 Refresh 不会发现从未注册的新插件。更新运行中的文件后，取消再勾选 `claude_bridge` 的 Loaded 复选框，重新加载。已打开且有未保存内容时不需要退出 Designer。

正常加载后菜单出现 **Designer Skill**，`http://127.0.0.1:58900/health` 返回版本。`session.json` 保存在插件目录，只读本机客户端使用。`GET /commands` 与 `POST /execute` 需要 Bearer token，客户端自动处理。不要将 token 放进 skill、输出报告或代码仓库。

## 客户端

```powershell
python "<skill>/scripts/sd_bridge.py" health
python "<skill>/scripts/sd_bridge.py" ping
python "<skill>/scripts/sd_bridge.py" commands
python "<skill>/scripts/sd_bridge.py" list_graphs
python "<skill>/scripts/sd_bridge.py" create_node --params-file "<workspace>/work/node.json"
```

所有正常响应为 `{ "ok": true, "data": ... }`（health/commands 顶层不同）。命令失败时客户端返回非零退出码，读取错误后修正输入。`--output` 可将完整响应存成 JSON；`--timeout` 为秒。**不自动重试写命令**；超时后用 `list_nodes` 等检查操作是否已经完成。

参数 JSON 形如：

```json
{
  "graph_id": "SkillCheck",
  "definition_id": "sbs::compositing::blend",
  "position": [300, 0]
}
```

库实例创建形如：

```json
{
  "graph_id": "SkillCheck",
  "package_path": "F:/Substance Designer3D/Adobe Substance 3D Designer/resources/packages/pattern_tile_generator.sbs",
  "resource_id": "tile_generator",
  "position": [0, 0]
}
```

这个包路径是本机示例。先通过 `search_nodes.py` 和 `list_package_resources` 查证目标安装中的真实路径/资源，不能复制到另一台电脑后直接假定仍然存在。

## 运行故障排查

- health 连接失败：确认 Designer 正在运行、插件已加载、菜单显示 Running；插件管理器查看报错。不调用系统 Python `import sd`。
- 没有 session.json：插件尚未成功初始化，或用户文档目录不同。不要手动编造 token。
- 端口占用：检查 58900 的占用进程以及是否重复加载，不杀其它服务。停止同一插件的旧实例后重新加载。
- 无当前图：调用 `list_graphs` 获取明确图标识，或在 UI 打开目标图。
- 属性或端口不存在：以 `get_node_properties` 返回的 ID/类型为准；展示名、XML 端口与运行时 ID 可能不同。
- 节点输出空：核对输入连接、图像格式、output usage、计算结果；未连接的滤镜不能代表正确效果。
- 运行旧版：health 应显示 `2.0.0`；复制文件后必须重载插件，不能只刷新文件列表。

## 边界

库索引是元数据，实际计算与素材来自本机 Designer。函数库条目仅供函数图检索，不表示当前桥接已支持任意内部函数图编辑；Pixel Processor/FX-Map 同理。导出的纹理格式与计算支持由本机引擎决定。所有更改遵循用户选定的图和保存路径。

## 命令速查

运行时 `commands` 为准。以下命令均在 Designer 主线程执行；除库查询等独立命令外，推荐传 `graph_id` 和 `package_uid`。

| 命令 | 用途 | 特有参数 |
|---|---|---|
| `ping` | Connection and graph status |  |
| `list_graphs` | List loaded graphs and package IDs |  |
| `create_graph` | Create a compositing graph; defaults to independent new package | `identifier`: required; `label`: optional; `resolution`: optional log2 1..14; `open`: default false |
| `list_nodes` | List nodes in selected graph |  |
| `get_node` | Inspect a node and its actual properties | `node_id`: required |
| `list_node_definitions` | Search atomic definitions in this graph type | `query`: optional; `offset`: default 0; `limit`: default 100; max 1000 |
| `get_node_definition` | Inspect atomic definition ports/defaults/types/enums | `definition_id`: required |
| `list_package_resources` | Load library package and inspect resources | `package_path`: absolute .sbs/.sbsar path; `query`: optional; `offset`: default 0; `limit`: default 100 |
| `create_node` | Create atomic node or library instance; rollback on failure | `definition_id`: atomic ID, OR package_path + resource_id; `package_path`: source library absolute path; `resource_id`: library identifier/path/URL; `position`: [x,y]; `properties`: input ID to JSON value; `annotations`: annotation ID to JSON value |
| `get_node_properties` | Inspect typed properties; omit node_id for graph | `node_id`: optional; `category`: input/output/annotation; default all |
| `set_node_property` | Set one typed property; omit node_id for graph | `node_id`: optional; `property_id`: required; `value`: scalar/vector/enum ID/array/struct; `category`: default input |
| `set_node_properties` | Set multiple typed properties with rollback | `node_id`: optional; `properties`: object of ID to value; `category`: default input |
| `list_connections` | List connections; node_id filters incoming connections | `node_id`: optional |
| `connect_nodes` | Connect explicit output and input ports | `source_node_id`: required; `source_property`: output ID; `target_node_id`: required; `target_property`: input ID; `replace`: default false |
| `disconnect_node_property` | Disconnect selected port connections | `node_id`: required; `property_id`: required; `category`: default input; `other_node_id`: optional filter |
| `move_node` | Move a node | `node_id`: required; `position`: [x,y] |
| `delete_node` | Delete selected node | `node_id`: required |
| `set_output_usage` | Set output usage, color space, identifier and label | `node_id`: Output node ID; `usage`: baseColor/normal/roughness/metallic/height/ambientOcclusion/etc; `usages`: optional array of name/components/color_space objects; `identifier`: optional; `label`: optional; `components`: R/G/B/A/RGB/RGBA; `color_space`: Linear/sRGB/etc |
| `save_package` | Save graph's .sbs package | `path`: absolute .sbs path; required for new package; `overwrite`: default false for another existing file |
| `export_textures` | Compute/export actual outputs; temporary resolution override | `output_dir`: absolute directory; `format`: png/exr/tga/bmp/tif/tiff/jpg/jpeg; `resolution`: optional log2 1..14; `overwrite`: default false |
| `add_blend_node` | Compatibility: create Blend node | `blending_mode`: default copy; `opacity`: 0..1; default 1 |

`get_node_properties` 不传 node_id 时查询图本身。`connect_nodes` 需 `source_node_id`、`source_property`、`target_node_id`、`target_property`；端口名来自查询结果。已有连接默认不替换；显式 `replace=true` 才会替换。`export_textures` 返回的 `success`、`errors`、`skipped` 也必须检查，不能只看HTTP成功。临时分辨率采用绝对模式并在导出后恢复。



## SD14 资源关闭限制

本次批量清理测试触发 Designer 14.0.2 原生 `unloadUserPackage` 长时间无响应，已通过只读 Python 栈采样定位。最终版不提供 `close_package`，也不自动批量卸载库资源。普通节点操作、参数、连接与导出已实测通过；关闭不需要的库应在 Designer UI 中小批量操作。用户有未保存内容时不得为恢复连接而强制退出 Designer。

创建图失败时会删除已创建的图；若刚创建了独立包，可能保留一个空包，以避免再次调用原生卸载接口。
