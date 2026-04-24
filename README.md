# Substance Designer

协助用户完成 Adobe Substance 3D Designer 相关工作流，通过本地 HTTP Server 插件远程操控 SD。

## When to trigger

- 用户提到 Substance Designer、.sbs/.sbsar 文件、程序化贴图
- 用户询问 PBR 材质创建、节点图、贴图烘焙
- 用户要求在 SD 中添加节点、导出贴图等操作
- 代码中导入了 `sd` 模块或引用 `SDApplication`、`SDPackage`、`SDGraph`

## Do NOT trigger

- 与 Substance 无关的通用图像编辑（Photoshop、GIMP）
- Substance Painter 相关问题（不同工具、不同 API）
- 与 Substance 集成无关的通用 3D 建模任务

## 远程控制架构

本 Skill 通过安装在 SD 中的 `claude_bridge` 插件实现远程操控：

```
用户对话 → Claude 生成命令 → curl POST http://127.0.0.1:58900/execute → SD 插件执行
```

### 插件安装

将 `sd_plugin/claude_bridge/` 文件夹复制到：
```
%USERPROFILE%\Documents\Adobe\Adobe Substance 3D Designer\python\sduserplugins\
```
重启 SD 后插件自动加载，HTTP Server 自动启动在端口 58900。

### API 端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/commands` | GET | 列出所有可用命令 |
| `/execute` | POST | 执行命令 |

### 请求格式

```json
POST /execute
{
  "command": "命令名",
  "params": { ... }
}
```

## 可用命令

### 1. ping — 健康检查

```bash
curl -X POST http://127.0.0.1:58900/execute -H "Content-Type: application/json" -d "{\"command\":\"ping\",\"params\":{}}"
```

### 2. add_blend_node — 添加 Blend 节点

在当前 Graph 中创建一个 Blend 节点。

参数：
- `blending_mode` (str): 混合模式，默认 "copy"
  - 可选: copy, add, subtract, multiply, max, min, switch, divide, overlay, screen, add_sub, burn, dodge, soft_light, hard_light, difference, exclusion
- `opacity` (float): 不透明度 0.0-1.0，默认 1.0

```bash
curl -X POST http://127.0.0.1:58900/execute -H "Content-Type: application/json" -d "{\"command\":\"add_blend_node\",\"params\":{\"blending_mode\":\"multiply\",\"opacity\":0.8}}"
```

### 3. export_textures — 导出贴图

导出当前 Graph 所有输出通道为图片文件。

参数：
- `output_dir` (str): 导出目录，默认桌面 SD_Export
- `format` (str): png/exr/tga/bmp，默认 "png"
- `resolution` (int|null): 分辨率 log2 值 (9=512, 10=1024, 11=2048, 12=4096)

```bash
curl -X POST http://127.0.0.1:58900/execute -H "Content-Type: application/json" -d "{\"command\":\"export_textures\",\"params\":{\"output_dir\":\"D:/SD_Export\",\"format\":\"png\"}}"
```

## 执行规范

当用户请求操作 SD 时，Claude 应按以下流程执行：

1. 先通过 `curl GET http://127.0.0.1:58900/health` 检查 SD 插件是否在线
2. 如果在线，通过 `curl POST /execute` 发送对应命令
3. 解析返回的 JSON 结果，向用户报告执行结果
4. 如果连接失败，提醒用户检查：SD 是否打开、插件是否安装、是否有 Graph 打开

## 核心知识

### 常用 PBR 输出通道

| 通道              | 格式          | 用途             |
|-------------------|--------------|------------------|
| Base Color        | sRGB / RGB   | 反照率/漫反射颜色 |
| Normal            | Linear / RGB | 法线贴图         |
| Roughness         | Linear / Gray| 微表面粗糙度     |
| Metallic          | Linear / Gray| 金属度           |
| Height            | Linear / Gray| 置换/视差        |
| Ambient Occlusion | Linear / Gray| 环境光遮蔽       |
| Emissive          | sRGB / RGB   | 自发光           |

### 最佳实践

1. **分辨率**: 使用 2 的幂次（256-4096），用 `$outputsize` 做动态分辨率
2. **色彩空间**: Normal/Roughness/Metallic 保持 Linear；Base Color 用 sRGB
3. **性能**: 尽量减少 Pixel Processor，优先使用原子节点
4. **平铺**: 发布前用 2x2 预览验证无缝平铺

## 响应指南

- 执行 SD 操作前，始终先检查插件连接状态
- 操作成功后，简洁报告结果（节点 ID、导出文件列表等）
- 操作失败时，给出明确的排查建议
- 描述节点图时，按链路逐步说明（源 → 处理 → 输出）
