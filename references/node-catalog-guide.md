# 节点库检索与使用指南

本目录保存当前安装版本的节点接口元数据。`node-reference.md` 是完整名称与资源路径速查，`node-catalog.json` 保存端口、参数类型、默认值、可见条件和下拉枚举。原子节点请查运行中 Designer 的定义接口；本索引不推测 `sbs::compositing::*` 定义 ID。

## 覆盖范围与边界

本次扫描 `resources/packages` 下 499 个 `.sbs` 文件，共收录 501 个可见合成图节点、169 个可见函数图资源、4,615 个合成图参数条目，解析错误为 0。955 个 `hideInLibrary=1` 的内部或旧版资源默认排除。在本机 Designer 14.0.2 中，501 个合成图节点已全部通过创建实例、查询属性和删除验证；尚未逐个验证渲染效果。169 个函数图仅完成索引提取。这里的“可见”指包的 XML 属性，资产浏览器还可能有自己的筛选规则。完整实测范围见 [validation.md](validation.md)。

索引只保存标识符和接口元数据，不包含 Adobe 节点实现、嵌入位图、图标或长篇帮助文本。它不扫描 `.sbsar`、用户自建库或原子定义；升级 Designer、变更库路径、安装其他包后，应重新生成。未出现的输出类型记为 `unspecified`，未识别的类型记为 `unknown`，不能凭名称推断。

## 搜索

在 skill 根目录执行，使用任意 Python 3.8 及以上版本：

```powershell
python scripts/search_nodes.py 洪泛填充 --details
python scripts/search_nodes.py tile_sampler --json
python scripts/search_nodes.py 法线 --limit 30
python scripts/search_nodes.py --category "Splines & Paths" --limit 0
python scripts/search_nodes.py length_vec3 --kind function --details
```

默认仅搜索合成图；`--kind function` 搜索函数图，`--kind all` 搜索两者。多个搜索词按 AND 匹配，空格、下划线和连字符归一化；完整标识符和显示名优先。`--limit 0` 返回全部匹配。中文词是辅助检索别名，不是 Adobe 的正式名称；未命中时使用英文显示名或标识符。

`--details` 展示真实端口 ID、参数默认值、枚举和可见条件。`--json` 还提供包根目录、完整相对包路径及全部字段，适合编排脚本。不要使用显示名称来连接端口，也不要从枚举显示顺序推导枚举数值。

## 正确选择和实例化节点

1. 从索引选择 `kind=compositing` 的条目，保留 `package` 和 `resource_id` 这一对值。资源标识符可能在不同包内重复，不能只凭名称选第一个。
2. 将 `source.packages_root` 与相对路径 `package` 拼接为磁盘路径，交给 Designer 包管理器加载。`library_url` 是相应的 `sbs://...` 库引用；包内资源 URL 使用 `pkg:///`，二者不是一回事。
3. 从已加载包中取得 `resource_id` 对应的图资源，确认类型为合成图后再实例化。保留大小写及包内组路径，例如 `Functions/Math/length_vec3` 是一个完整资源路径。
4. 查询新建节点的实时属性，使用其真实输入、输出和参数 ID 连接和设值。XML 提供候选接口，运行时属性决定当前节点和引擎真正支持什么。
5. 检查 `visible_if`、灰度/彩色类型、枚举和图的计算结果。存在条件隐藏的输入时，先设置控制参数，再查询节点属性。

`kind=function` 的条目属于函数图，供动态参数、Pixel Processor 等函数上下文使用。其 `outputs` 表示返回值，`id=null`；它不是可以接到普通合成图节点上的命名输出端口。函数参数在 `inputs`，`parameters` 为空。

合成图的 `inputs` 包含可连接参数；`parameters` 包含非图像参数。因此启用了连接的数值参数会同时出现在两处，这是同一个参数的两种用途，不能重复创建。参数 `default` 来自包中声明的默认值，不是用户当前图里的值。UI 的 `min/max` 是控件范围，`clamp=0` 时不能把它当作强制约束。

## 常用节点的实际资源路径

下列 `package` 都相对于 Designer 的 `resources/packages`；`library_url` 为 `sbs://` 加此列内容。此表仅列常用项，完整 670 项见 `node-reference.md`。

| 用途 / 显示名 | package | resource_id |
|---|---|---|
| 基础形状 / Shape | `pattern_shape.sbs` | `shape` |
| 砖墙 / Brick Generator | `pattern_brick_generator.sbs` | `brick_generator` |
| 平铺灰度 / Tile Generator Grayscale | `pattern_tile_generator.sbs` | `tile_generator` |
| 平铺彩色 / Tile Generator Color | `pattern_tile_generator.sbs` | `tile_generator_color` |
| 贴图控制平铺 / Tile Sampler Grayscale | `pattern_tile_sampler.sbs` | `tile_sampler` |
| 彩色采样 / Tile Sampler Color | `pattern_tile_sampler.sbs` | `tile_sampler_color` |
| 柏林噪波 / Perlin Noise | `noise_perlin_noise.sbs` | `perlin_noise` |
| 分形噪波 / Fractal Sum Base | `noise_fractal_sum_base.sbs` | `fractal_sum_base_2` |
| 黑白斑点 / BnW Spots 1 | `noise_bnw_spots_1.sbs` | `bnw_spots_1` |
| 污渍 / Grunge Map 001 | `noise_grunge_map_001.sbs` | `grunge_map_001` |
| 自动色阶 / Auto Levels | `auto_levels.sbs` | `auto_levels` |
| 阈值扫描 / Histogram Scan | `histogram_scan.sbs` | `histogram_scan` |
| 高质量灰度模糊 / Blur HQ Grayscale | `blur_hq.sbs` | `blur_hq_grayscale` |
| 斜率灰度模糊 / Slope Blur Grayscale | `slope_blur.sbs` | `slope_blur_grayscale_2` |
| 向量扭曲 / Vector Warp Grayscale | `vector_warp.sbs` | `vector_warp_grayscale` |
| 边缘 / Edge Detect | `edge_detect.sbs` | `edge_detect` |
| 倒角 / Bevel | `bevel.sbs` | `bevel` |
| 洪泛区域 / Flood Fill | `flood_fill_2.sbs` | `flood_fill` |
| 区域渐变 / Flood Fill to Gradient | `flood_fill_2.sbs` | `flood_fill_to_gradient_2` |
| 区域随机灰度 / Flood Fill to Random Grayscale | `flood_fill_2.sbs` | `flood_fill_to_random_grayscale` |
| 区域图案映射 / Flood Fill Mapper Color | `floodfill_mapper.sbs` | `floodfill_mapper_color` |
| 法线组合 / Normal Combine | `normal_combine.sbs` | `normal_combine` |
| 世界单位高度转法线 | `height_to_normal_world_units.sbs` | `height_to_normal_world_units_2` |
| 曲率 / Curvature Smooth | `curvature_smooth_v2.sbs` | `curvature_smooth_v2` |
| 高度 AO / Ambient Occlusion (HBAO) | `hbao_2.sbs` | `hbao` |
| 光线追踪 AO / Ambient Occlusion (RTAO) | `rt_ao_v2.sbs` | `rt_ao` |
| 灰度安全变换 / Safe Transform Grayscale | `safe_transform.sbs` | `safe_transform_grayscale` |
| 灰度三平面 / Triplanar Grayscale | `triplanar.sbs` | `triplanar_grayscale_3` |
| 网格蒙版 / Mask Builder | `mg_mask_builder.sbs` | `mg_mask_builder_2` |
| 金属边缘磨损 / Metal Edge Wear | `mg_metal_edge_wear.sbs` | `mg_metal_edge_wear` |
| 高度混合 / Height Blend | `height_blend.sbs` | `height_blend` |
| 多通道材质混合 / Material Blend | `material_blend.sbs` | `material_blend` |
| 材质高度混合 / Material Height Blend | `material_height_blend.sbs` | `material_height_blend` |
| 蒙版转路径 / Mask to Paths | `paths_tools.sbs` | `mask_to_paths` |
| 三次样条 / Spline (Cubic) | `spline_tools.sbs` | `spline_cubic` |
| 样条渲染 / Spline Render | `spline_tools.sbs` | `spline_render` |

例如 `tile_generator.sbs` 和 `flood_fill.sbs` 仍存在于本机安装目录，但当前公开版本分别位于 `pattern_tile_generator.sbs` 和 `flood_fill_2.sbs`。这正是先搜索索引、再按包与资源 ID 实例化的原因。也不要把库中的封装图参数直接套到同名原子节点上：它们的参数 ID 和枚举值可能不同。

## 按目标组织节点

| 目标 | 组合思路 | 使用要点 |
|---|---|---|
| 程序化砖墙、瓷砖 | Shape / Tile Generator / Tile Sampler → 边缘或倒角 → 高度 | 图案数、缩放和随机偏移分开控制；使用贴图输入时先查对应枚举和输入 ID。 |
| 石块逐块差异 | 二值区域 → Flood Fill → 随机灰度 / 渐变 / Mapper | Flood Fill 输出编码区域信息，应交给对应下游节点，不应把它直接当作普通颜色图混合。 |
| 石材表面微细节 | Perlin / Fractal / Spots / Grunge → 直方图调整 → 高度混合 | 分开控制大形、裂纹和细噪波频率；提高细噪波强度后检查法线是否过度。 |
| 木纹、拉伸纹理 | 噪波或条纹 → 变换 → Warp / Directional Warp 类 → 色彩映射 | 灰度变形图与颜色图有不同作用；查明扭曲输入和方向参数再连接。 |
| 磨损和污垢蒙版 | 烘焙网格贴图 → Mask Builder / Metal Edge Wear 等 Mesh Adaptive 节点 | 先查询必需的曲率、AO、位置、法线等输入；缺少烘焙数据时无法仅靠参数弥补。 |
| 高度转表面细节 | 高度 → 法线、AO、曲率相关节点 | 区分高度输入和法线输入；法线格式、单位和引擎设置按实际节点确认。 |
| 多通道材质叠加 | 两组材质通道 → Material Blend / Material Height Blend | 同时核对 basecolor、normal、roughness、metallic、height 等实际端口，保持材质通道对应。 |
| 路径与样条图案 | Mask to Paths / Spline → 路径或样条处理 → Spline Render | 中间连线承载路径数据；渲染成纹理后才接入普通颜色或灰度处理链。 |
| 环境和灯光预览 | 3D View 分类中的形状、渐变、HDRI 相关图 | 此类节点的目标不同于表面 PBR 输出，按分类和输入用途选择。 |

## 重建索引

```powershell
python scripts/build_node_catalog.py "F:\Substance Designer3D\Adobe Substance 3D Designer\resources\packages"
```

换机器时替换最后的安装路径即可。该命令更新 `references/node-catalog.json` 与自动生成的 `references/node-reference.md`，不改本指南、不修改 Designer 工程。`--output` 和 `--reference` 可指定输出文件，`--include-hidden` 可额外纳入内部资源；隐藏资源通常是实现细节或旧版本，需明确知道用途才选用。

JSON 顶层为 `schema_version`、`source`、`stats`、`errors`、`nodes`。节点稳定定位键是 `(package, resource_id, kind)`。`errors` 记录具体无法解析的包；只要有错误脚本就以非零状态退出，同时保留已成功提取的条目，不能把部分结果当作完整扫描。
