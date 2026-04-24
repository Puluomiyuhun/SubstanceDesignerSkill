# Substance Designer 节点速查表

## 生成器节点

| 节点               | 说明                       |
|--------------------|---------------------------|
| Uniform Color      | 纯色输出                   |
| Gradient Linear    | 线性渐变                   |
| Brick Generator    | 程序化砖墙图案             |
| Tile Generator     | 灵活的平铺图案生成器       |
| Shape              | 基础几何形状（圆、方）     |
| Perlin Noise       | 经典柏林噪波               |
| Fractal Sum Base   | 多八度分形噪波             |
| Gaussian Noise     | 高斯随机噪波               |
| Cells / Voronoi    | 细胞/泰森多边形图案        |
| Moisture Noise     | 有机水渍状图案             |
| Grunge Map         | 预置污渍纹理               |
| BnW Spots          | 黑白斑点图案               |

## 滤镜节点

| 节点               | 说明                       |
|--------------------|---------------------------|
| Levels             | 重映射输入强度范围         |
| Blur / Blur HQ     | 高斯模糊（HQ 更高质量）   |
| Sharpen            | 锐化                       |
| Warp               | 使用副输入进行扭曲变形     |
| Directional Warp   | 沿指定方向扭曲             |
| Normal             | 从高度图生成法线贴图       |
| Curvature          | 从法线提取曲率             |
| Ambient Occlusion  | 从高度图计算 AO            |
| Edge Detect        | 边缘检测                   |
| Histogram Scan     | 带柔和边缘的阈值处理       |
| Slope Blur         | 由贴图驱动的方向模糊       |
| Non-Uniform Blur   | 逐像素强度控制的模糊       |
| Auto Levels        | 自动重映射到完整强度范围   |
| Invert             | 反转灰度或颜色             |

## 混合节点 (Blend) 模式

| 模式               | 说明                       |
|--------------------|---------------------------|
| Copy               | 直接复制（默认）           |
| Add (Linear Dodge) | 相加提亮                   |
| Subtract           | 相减压暗                   |
| Multiply           | 正片叠底（变暗）           |
| Screen             | 滤色（变亮）               |
| Overlay            | 叠加（Multiply + Screen）  |
| Max (Lighten)      | 取较亮值                   |
| Min (Darken)       | 取较暗值                   |
| Switch             | 二元切换                   |
| Divide             | 除法                       |
| Burn               | 颜色加深                   |
| Dodge              | 颜色减淡                   |
| Soft Light         | 柔光                       |
| Hard Light         | 强光                       |
| Difference         | 差值                       |
| Exclusion          | 排除                       |

## 输出节点规范

| 输出标识符          | 用途         | 位深度        |
|--------------------|-------------|---------------|
| basecolor          | 反照率       | 8-bit sRGB    |
| normal             | 法线贴图     | 16-bit Linear |
| roughness          | 粗糙度       | 8-bit Linear  |
| metallic           | 金属度       | 8-bit Linear  |
| height             | 置换         | 16-bit Linear |
| ambientocclusion   | 环境光遮蔽   | 8-bit Linear  |
| emissive           | 自发光       | 8-bit sRGB    |
| opacity            | 透明度/蒙版  | 8-bit Linear  |
