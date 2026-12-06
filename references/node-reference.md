# Substance Designer 节点速查（本机库元数据）

由 `scripts/build_node_catalog.py` 自动生成。详细参数与枚举见 `node-catalog.json`；检索和使用说明见 `node-catalog-guide.md`。

扫描 499 个 `.sbs`，收录 501 个合成图、169 个函数图；隐藏实现资源跳过 955 个，解析错误 0 个。

这里的‘可见’指 XML 没有 `hideInLibrary=1`，不是逐个运行验证。显示名不能当作节点定义 ID；库节点须加载包，再按 `resource_id` 找资源。

`package` 相对安装目录的 `resources/packages`。库 URL 是 `sbs://` 加该相对路径。`resource_id` 保留包内 group 层次和大小写。

原子节点不属于此 `.sbs` 索引；应从运行中 Designer 的定义列表查询。函数图用于函数上下文，不可直接作为合成图实例。

## 合成图节点

### 3D View

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Blackbody | `blackbody.sbs` | `blackbody` | 0 / 1 / 1 |
| Color Temperature Adjustment | `color_temperature_adjustment.sbs` | `color_temperature_adjustment` | 1 / 1 / 3 |
| Exposure | `exposure.sbs` | `exposure` | 1 / 1 / 1 |
| Exposure Preview | `hdr_exposure_preview.sbs` | `hdr_exposure_preview` | 1 / 1 / 2 |
| Gradient 2 Points | `panorama_gradients.sbs` | `panorama_gradient_2_points` | 0 / 1 / 6 |
| Gradient Linear | `panorama_gradients.sbs` | `panorama_gradient_linear` | 0 / 1 / 4 |
| HDR Merge | `hdr_merge.sbs` | `hdr_merge_2` | 16 / 1 / 4 |
| Line Light | `panorama_shape.sbs` | `panorama_line_light` | 3 / 1 / 28 |
| Nadir Extract | `panorama_nadir_extract.sbs` | `nadir_extract` | 1 / 1 / 3 |
| Nadir Patch | `panorama_nadir_patch.sbs` | `panorama_nadir_patch` | 2 / 1 / 11 |
| Panorama 3D Position | `panorama_position.sbs` | `panorama_3d_position` | 0 / 1 / 1 |
| Panorama Rotation | `panorama_rotation.sbs` | `panorama_rotation` | 1 / 1 / 4 |
| Physical Sun/Sky | `panorama_physical_sun_sky.sbs` | `panorama_physical_sun_sky` | 0 / 1 / 8 |
| Plane Light | `panorama_shape.sbs` | `panorama_plane_light` | 3 / 1 / 25 |
| Shape Light | `panorama_shape.sbs` | `panorama_shape_2` | 2 / 1 / 16 |
| Sphere Light | `panorama_shape.sbs` | `panorama_sphere_light` | 2 / 1 / 20 |
| Straighten Horizon | `panorama_straighten_horizon.sbs` | `panorama_straighten_horizon` | 1 / 1 / 4 |

### Filter

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| 3D Texture Offset Color | `3d_texture_transform.sbs` | `3d_texture_offset_color` | 1 / 1 / 2 |
| 3D Texture Offset Grayscale | `3d_texture_transform.sbs` | `3d_texture_offset_grayscale` | 1 / 1 / 2 |
| 3D Texture Position | `3d_texture_position.sbs` | `3d_texture_position` | 0 / 1 / 1 |
| 3D Texture SDF | `3d_texture_jump_flood.sbs` | `3d_texture_sdf` | 1 / 1 / 3 |
| 3D Texture Surface Render | `3d_texture_render.sbs` | `3d_texture_surface_render` | 2 / 1 / 10 |
| 3D Texture Volume Render | `3d_texture_render.sbs` | `3d_texture_volume_render_light` | 2 / 1 / 20 |
| ACESCg to Linear sRGB | `color_space_conversion.sbs` | `acescg_to_linear_srgb` | 1 / 1 / 0 |
| ACEScg to sRGB | `color_space_conversion.sbs` | `acescg_to_srgb` | 1 / 1 / 0 |
| Alpha Merge | `rgb-a_merge.sbs` | `rgb-a_merge` | 2 / 1 / 0 |
| Alpha Split | `rgb-a_split.sbs` | `rgb-a_split` | 1 / 2 / 0 |
| Ambient Occlusion (HBAO) | `hbao_2.sbs` | `hbao` | 1 / 1 / 8 |
| Ambient Occlusion (RTAO) | `rt_ao_v2.sbs` | `rt_ao` | 1 / 1 / 7 |
| Anisotropic Blur Color | `anisotropic_blur.sbs` | `anisotropic_blur` | 1 / 1 / 4 |
| Anisotropic Blur Grayscale | `anisotropic_blur.sbs` | `anisotropic_blur_grayscale` | 1 / 1 / 4 |
| Anisotropic Kuwahara Color | `anisotropic_kuwahara.sbs` | `anisotropic_kuwahara_color` | 5 / 2 / 10 |
| Anisotropic Kuwahara Grayscale | `anisotropic_kuwahara.sbs` | `anisotropic_kuwahara_grayscale` | 5 / 2 / 9 |
| Apply Color Palette | `quantize_color.sbs` | `apply_color_palette` | 2 / 1 / 0 |
| Auto Crop Color | `auto_crop.sbs` | `auto_crop_color` | 1 / 1 / 3 |
| Auto Crop Grayscale | `auto_crop.sbs` | `auto_crop_grayscale` | 1 / 1 / 2 |
| Auto Levels | `auto_levels.sbs` | `auto_levels` | 1 / 1 / 1 |
| Bent Normal | `rt_bent_normal_v2.sbs` | `rt_bent_normal` | 1 / 1 / 8 |
| Bevel | `bevel.sbs` | `bevel` | 2 / 2 / 7 |
| Bevel Smooth | `bevel_smooth.sbs` | `bevel_smooth` | 3 / 2 / 9 |
| Blur HQ Color | `blur_hq.sbs` | `blur_hq` | 1 / 1 / 2 |
| Blur HQ Grayscale | `blur_hq.sbs` | `blur_hq_grayscale` | 1 / 1 / 2 |
| Cartesian To Polar Color | `cartesian_polar_transformation.sbs` | `cartesian_to_polar` | 1 / 1 / 0 |
| Cartesian To Polar Grayscale | `cartesian_polar_transformation.sbs` | `cartesian_to_polar_grayscale` | 1 / 1 / 0 |
| Channel Mixer | `channel_mixer.sbs` | `channel_mixer` | 1 / 1 / 4 |
| Chrominance Extract | `chrominance_extract.sbs` | `chrominance_extract` | 1 / 1 / 0 |
| Clamp Color | `clamp.sbs` | `clamp` | 1 / 1 / 3 |
| Clamp Grayscale | `clamp.sbs` | `clamp_grayscale` | 1 / 1 / 2 |
| Clone | `clone.sbs` | `clone` | 2 / 1 / 2 |
| Color | `blend.sbs` | `color` | 3 / 1 / 2 |
| Color Burn | `blend.sbs` | `color_burn` | 3 / 1 / 2 |
| Color Dodge | `blend.sbs` | `color_dodge` | 3 / 1 / 2 |
| Color Match | `color_match.sbs` | `color_match` | 4 / 2 / 15 |
| Color to Mask | `color_to_mask.sbs` | `color_to_mask` | 1 / 1 / 5 |
| Contrast/Luminosity Color | `contrast_luminosity.sbs` | `contrast_luminosity` | 1 / 1 / 2 |
| Contrast/Luminosity Grayscale | `contrast_luminosity.sbs` | `contrast_luminosity_grayscale` | 1 / 1 / 2 |
| Create Color Palette (16) | `quantize_color.sbs` | `create_color_palette_16colors` | 2 / 2 / 18 |
| Cross Section | `cross_section.sbs` | `cross_section` | 1 / 1 / 16 |
| Curvature | `curvature.sbs` | `curvature` | 1 / 1 / 3 |
| Curvature Smooth | `curvature_smooth_v2.sbs` | `curvature_smooth_v2` | 1 / 3 / 2 |
| Curvature Sobel | `curvature_sobel.sbs` | `curvature_sobel` | 1 / 1 / 2 |
| Difference | `blend.sbs` | `difference` | 3 / 1 / 2 |
| Diffusion Color | `diffusion.sbs` | `diffusion_color` | 3 / 1 / 5 |
| Diffusion Grayscale | `diffusion.sbs` | `diffusion_grayscale` | 3 / 1 / 3 |
| Diffusion UV | `diffusion.sbs` | `diffusion_uv` | 2 / 1 / 1 |
| Directional Distance | `directional_distance.sbs` | `directional_distance` | 3 / 2 / 6 |
| Dissolve | `blend.sbs` | `dissolve_2` | 3 / 1 / 2 |
| Edge Detect | `edge_detect.sbs` | `edge_detect` | 1 / 1 / 4 |
| Emboss With Gloss | `emboss_with_gloss.sbs` | `emboss_with_gloss` | 2 / 1 / 5 |
| Extend Shape Color | `extend_shape.sbs` | `extend_shape_color` | 1 / 1 / 8 |
| Extend Shape Grayscale | `extend_shape.sbs` | `extend_shape_grayscale` | 1 / 1 / 11 |
| Facing Normal | `facing_normal.sbs` | `facing_normal` | 1 / 1 / 0 |
| Flood Fill | `flood_fill_2.sbs` | `flood_fill` | 1 / 2 / 3 |
| Flood Fill Mapper Color | `floodfill_mapper.sbs` | `floodfill_mapper_color` | 13 / 1 / 23 |
| Flood Fill Mapper Grayscale | `floodfill_mapper.sbs` | `floodfill_mapper_grayscale` | 13 / 1 / 22 |
| Flood Fill to BBox Size | `flood_fill_2.sbs` | `flood_fill_to_bbox_size` | 1 / 1 / 1 |
| Flood Fill to Color | `flood_fill_2.sbs` | `flood_fill_to_color` | 2 / 1 / 2 |
| Flood Fill to Gradient | `flood_fill_2.sbs` | `flood_fill_to_gradient_2` | 3 / 1 / 7 |
| Flood Fill to Grayscale | `flood_fill_2.sbs` | `flood_fill_to_grayscale` | 2 / 1 / 2 |
| Flood Fill to Index | `floodfill_to_index.sbs` | `floodfill_to_index` | 2 / 4 / 3 |
| Flood Fill to Position | `flood_fill_2.sbs` | `flood_fill_to_position` | 1 / 1 / 0 |
| Flood Fill to Random Color | `flood_fill_2.sbs` | `flood_fill_to_random_color` | 1 / 1 / 0 |
| Flood Fill to Random Grayscale | `flood_fill_2.sbs` | `flood_fill_to_random_grayscale` | 1 / 1 / 0 |
| FXAA Color | `fxaa.sbs` | `fxaa_color` | 1 / 1 / 1 |
| FXAA Grayscale | `fxaa.sbs` | `fxaa_grayscale` | 1 / 1 / 0 |
| Get Size Color | `value_get_size.sbs` | `get_size_color` | 1 / 1 / 0 |
| Get Size Grayscale | `value_get_size.sbs` | `get_size_grayscale` | 1 / 1 / 0 |
| Glow Color | `glow.sbs` | `glow` | 1 / 1 / 4 |
| Glow Grayscale | `glow.sbs` | `glow_grayscale` | 1 / 1 / 3 |
| Grayscale Conversion Advanced | `grayscale_conversion_advanced.sbs` | `grayscale_conversion_advanced` | 1 / 1 / 1 |
| Hald CLUT | `hald_clut.sbs` | `hald_clut` | 2 / 1 / 1 |
| HDR Range Viewer Color | `hdr_range_viewer.sbs` | `hdr_range_viewer` | 1 / 1 / 2 |
| HDR Range Viewer Grayscale | `hdr_range_viewer.sbs` | `hdr_range_viewer_grayscale` | 1 / 1 / 2 |
| Height Map Frequencies Mapper | `height_map_frequencies_mapper.sbs` | `height_map_frequencies_mapper` | 1 / 2 / 1 |
| Height Normal Blender | `height_normal_blend.sbs` | `height_normal_blend` | 2 / 1 / 2 |
| Height to Normal World Units | `height_to_normal_world_units.sbs` | `height_to_normal_world_units_2` | 1 / 1 / 4 |
| Highpass Color | `highpass.sbs` | `highpass` | 1 / 1 / 1 |
| Highpass Grayscale | `highpass.sbs` | `highpass_grayscale` | 1 / 1 / 1 |
| Histogram Compute | `histogram_tools.sbs` | `histogram_compute` | 1 / 2 / 1 |
| Histogram Equalize | `histogram_tools.sbs` | `histogram_equalize` | 1 / 1 / 2 |
| Histogram Range  | `histogram_range.sbs` | `histogram_range` | 1 / 1 / 2 |
| Histogram Render | `histogram_tools.sbs` | `histogram_render` | 1 / 1 / 5 |
| Histogram Scan | `histogram_scan.sbs` | `histogram_scan` | 1 / 1 / 3 |
| Histogram Select | `histogram_select.sbs` | `histogram_select` | 1 / 1 / 3 |
| Histogram Shift | `histogram_shift.sbs` | `histogram_shift` | 1 / 1 / 1 |
| ID To Mask Grayscale | `id_to_mask.sbs` | `id_to_mask_grayscale` | 1 / 1 / 3 |
| Invert Color | `invert.sbs` | `invert` | 1 / 1 / 1 |
| Invert Grayscale | `invert.sbs` | `invert_grayscale` | 1 / 1 / 1 |
| Lighting Cancel High Frequencies | `lighting_cancel_hf.sbs` | `lighting_cancel_hf` | 1 / 1 / 2 |
| Lighting Cancel Low Frequencies | `lighting_cancel_lf.sbs` | `lighting_cancel_lf` | 1 / 1 / 1 |
| Linear Burn | `blend.sbs` | `linear_burn` | 3 / 1 / 2 |
| Linear sRGB to ACEScg | `color_space_conversion.sbs` | `linear_srgb_to_acescg` | 1 / 1 / 0 |
| Linear sRGB to sRGB Color | `color_space_conversion.sbs` | `linear_srgb_to_srgb` | 1 / 1 / 0 |
| Linear sRGB to sRGB Grayscale | `color_space_conversion.sbs` | `linear_srgb_to_srgb_grayscale` | 1 / 1 / 0 |
| Luminance Highpass | `luminance_highpass.sbs` | `luminance_highpass` | 1 / 1 / 1 |
| Luminosity | `blend.sbs` | `luminosity` | 3 / 1 / 2 |
| Make It Tile Patch Color | `make_it_tile_patch.sbs` | `make_it_tile_patch` | 1 / 1 / 12 |
| Make It Tile Patch Grayscale | `make_it_tile_patch_grayscale.sbs` | `make_it_tile_patch_grayscale` | 1 / 1 / 12 |
| Make It Tile Photo Color | `make_it_tile_photo.sbs` | `make_it_tile_photo` | 1 / 1 / 6 |
| Make It Tile Photo Grayscale | `make_it_tile_photo_grayscale.sbs` | `make_it_tile_photo_grayscale` | 1 / 1 / 6 |
| Min Max | `min_max.sbs` | `min_max` | 1 / 2 / 0 |
| Mirror Color | `mirror.sbs` | `mirror` | 1 / 1 / 6 |
| Mirror Grayscale | `mirror.sbs` | `mirror_grayscale` | 1 / 1 / 6 |
| Modify Color Palette | `quantize_color.sbs` | `modify_color_palette` | 2 / 2 / 10 |
| Mosaic Color | `mosaic.sbs` | `mosaic` | 2 / 1 / 2 |
| Mosaic Grayscale | `mosaic.sbs` | `mosaic_grayscale` | 2 / 1 / 2 |
| Multidir. Warp Color | `multi_directional_warp.sbs` | `multi_directional_warp_color` | 2 / 1 / 4 |
| Multidir. Warp Grayscale | `multi_directional_warp.sbs` | `multi_directional_warp_grayscale` | 2 / 1 / 4 |
| Multiswitch Color | `blend_switch.sbs` | `multi_switch` | 20 / 1 / 2 |
| Multiswitch Grayscale | `blend_switch.sbs` | `multi_switch_grayscale` | 20 / 1 / 2 |
| Noise Upscale 1 | `noise_upscale_1.sbs` | `noise_upscale_1` | 1 / 1 / 4 |
| Noise Upscale 2 | `noise_upscale_2.sbs` | `noise_upscale_2` | 1 / 1 / 4 |
| Noise Upscale 3 | `noise_upscale_3.sbs` | `noise_upscale_3` | 2 / 1 / 0 |
| Non-Square Transform Color | `non_square_transform.sbs` | `non_square_transform` | 1 / 1 / 6 |
| Non-Square Transform Grayscale | `non_square_transform.sbs` | `non_square_transform_greyscale` | 1 / 1 / 6 |
| Non-Uniform Blur Color | `non_uniform_blur.sbs` | `non_uniform_blur` | 2 / 1 / 6 |
| Non-Uniform Blur Grayscale | `non_uniform_blur.sbs` | `non_uniform_blur_grayscale` | 2 / 1 / 6 |
| Non-Uniform Dir. Warp Color | `non_uniform_directional_warp.sbs` | `non_uniform_directional_warp_color` | 3 / 1 / 7 |
| Non-Uniform Dir. Warp Grayscale | `non_uniform_directional_warp.sbs` | `non_uniform_directional_warp_grayscale` | 3 / 1 / 7 |
| Non-Uniform Histogram Scan | `histogram_scan_non_uniform.sbs` | `histogram_scan_non_uniform` | 3 / 1 / 4 |
| Non-Uniform Rotation Color | `non_uniform_rotation.sbs` | `non_uniform_rotation_color` | 3 / 1 / 6 |
| Non-Uniform Rotation Grayscale | `non_uniform_rotation.sbs` | `non_uniform_rotation_grayscale` | 3 / 1 / 6 |
| Normal Blend | `normal_blend.sbs` | `normal_blend` | 3 / 1 / 2 |
| Normal Combine | `normal_combine.sbs` | `normal_combine` | 2 / 1 / 1 |
| Normal Intensity | `normal_intensity.sbs` | `normal_intensity` | 1 / 1 / 1 |
| Normal Invert | `normal_invert.sbs` | `normal_invert` | 1 / 1 / 4 |
| Normal normalize | `normal_normalise.sbs` | `normal_normalise` | 1 / 1 / 0 |
| Normal Sobel | `normal_sobel.sbs` | `normal_sobel_2` | 1 / 1 / 2 |
| Normal to Height | `normal_to_height_2.sbs` | `normal_to_height` | 1 / 1 / 3 |
| Normal To Height HQ | `normal_to_height_hq.sbs` | `normal_to_height_hq` | 1 / 1 / 5 |
| Normal Transform | `normal_transform.sbs` | `normal_transform` | 1 / 1 / 4 |
| Normal Uncombine | `normal_uncombine.sbs` | `normal_uncombine` | 2 / 2 / 2 |
| Normal Vector Rotation | `normal_vector_rotation.sbs` | `normal_vector_rotation` | 2 / 1 / 2 |
| Polar to Cartesian Color | `cartesian_polar_transformation.sbs` | `polar_to_cartesian` | 1 / 1 / 0 |
| Polar to Cartesian Grayscale | `cartesian_polar_transformation.sbs` | `polar_to_cartesian_grayscale` | 1 / 1 / 0 |
| Pow Color | `pow.sbs` | `pow` | 1 / 1 / 1 |
| Pow Grayscale | `pow.sbs` | `pow_grayscale` | 1 / 1 / 1 |
| Premultiplied to Straight | `pre_multiply_straight.sbs` | `premult_to_straight` | 1 / 1 / 0 |
| Quad Transform Color | `quad_transform.sbs` | `quad_transform` | 1 / 1 / 8 |
| Quad Transform Grayscale | `quad_transform.sbs` | `quad_transform_grayscale` | 1 / 1 / 8 |
| Quantize Color | `quantize_color.sbs` | `quantize_color` | 1 / 4 / 7 |
| Quantize Color (Simple) | `quantize.sbs` | `quantize` | 1 / 1 / 4 |
| Quantize Grayscale | `quantize_2.sbs` | `quantize_grayscale` | 2 / 1 / 4 |
| Radial Blur Color | `radial_blur.sbs` | `radial_blur` | 1 / 1 / 3 |
| Radial Blur Grayscale | `radial_blur.sbs` | `radial_blur_grayscale` | 1 / 1 / 3 |
| Reaction Diffusion Fast | `reaction_diffusion.sbs` | `reaction_diffusion` | 1 / 1 / 2 |
| Replace Color | `replace_color.sbs` | `replace_color` | 1 / 1 / 2 |
| Replace Color Range | `replace_color.sbs` | `replace_color_range` | 1 / 1 / 4 |
| RGBA Merge | `rgba_merge.sbs` | `rgba_merge` | 4 / 1 / 0 |
| RGBA Split | `rgba_split.sbs` | `rgba_split` | 1 / 4 / 0 |
| RT Irradiance | `rt_irradiance.sbs` | `rt_irradiance` | 5 / 2 / 9 |
| RT Shadows | `rt_shadows_v2.sbs` | `rt_shadows` | 1 / 1 / 12 |
| Safe Transform Color | `safe_transform.sbs` | `safe_transform` | 1 / 1 / 9 |
| Safe Transform Grayscale | `safe_transform.sbs` | `safe_transform_grayscale` | 1 / 1 / 9 |
| Shadows | `shadows.sbs` | `shadows` | 1 / 1 / 4 |
| Shape Drop Shadow Color | `shape_shadow.sbs` | `shape_drop_shadow_color` | 1 / 2 / 8 |
| Shape Drop Shadow Grayscale | `shape_shadow.sbs` | `shape_drop_shadow_grayscale` | 1 / 2 / 8 |
| Shape Glow Color | `shape_glow.sbs` | `shape_glow_color` | 1 / 2 / 7 |
| Shape Glow Grayscale | `shape_glow.sbs` | `shape_glow_grayscale` | 1 / 2 / 7 |
| Shape Stroke Color | `shape_stroke.sbs` | `shape_stroke_color` | 1 / 2 / 5 |
| Shape Stroke Grayscale | `shape_stroke.sbs` | `shape_stroke_grayscale` | 1 / 2 / 5 |
| Skew Color | `skew.sbs` | `skew` | 1 / 1 / 3 |
| Skew Grayscale | `skew.sbs` | `skew_grayscale` | 1 / 1 / 3 |
| Slope Blur Color | `slope_blur.sbs` | `slope_blur` | 2 / 1 / 3 |
| Slope Blur Grayscale | `slope_blur.sbs` | `slope_blur_grayscale_2` | 2 / 1 / 3 |
| sRGB to ACESCg | `color_space_conversion.sbs` | `srgb_to_acescg` | 1 / 1 / 0 |
| sRGB to Linear sRGB Color | `color_space_conversion.sbs` | `srgb_to_linear_srgb` | 1 / 1 / 0 |
| sRGB to Linear sRGB Grayscale | `color_space_conversion.sbs` | `srgb_to_linear_srgb_grayscale` | 1 / 1 / 0 |
| Straight to Premultiplied | `pre_multiply_straight.sbs` | `straight_to_premult` | 1 / 1 / 0 |
| Summed Area Table | `summed_area_table.sbs` | `summed_area_table` | 1 / 1 / 0 |
| Swirl Color | `swirl.sbs` | `swirl` | 1 / 1 / 3 |
| Swirl Grayscale | `swirl.sbs` | `swirl_grayscale` | 1 / 1 / 3 |
| Switch Color | `blend_switch.sbs` | `switch` | 2 / 1 / 1 |
| Switch Grayscale | `blend_switch.sbs` | `switch_grayscale` | 2 / 1 / 1 |
| Symmetry | `symmetry.sbs` | `symmetry` | 1 / 1 / 2 |
| Symmetry Slice | `symmetry_slice.sbs` | `symmetry_slice` | 1 / 1 / 5 |
| Threshold | `threshold.sbs` | `threshold` | 1 / 1 / 2 |
| Trapezoid Transform Color | `trapezoid_transform.sbs` | `trapezoid_transform` | 1 / 1 / 4 |
| Trapezoid Transform Grayscale | `trapezoid_transform.sbs` | `trapezoid_transform_grayscale` | 1 / 1 / 4 |
| Uber Emboss | `uber_emboss.sbs` | `uber_emboss` | 2 / 1 / 9 |
| Vector Morph Color | `vector_morph.sbs` | `vector_morph` | 2 / 1 / 1 |
| Vector Morph Grayscale | `vector_morph.sbs` | `vector_morph_grayscale` | 2 / 1 / 1 |
| Vector Warp Color | `vector_warp.sbs` | `vector_warp` | 2 / 1 / 2 |
| Vector Warp Grayscale | `vector_warp.sbs` | `vector_warp_grayscale` | 2 / 1 / 2 |

### Filters

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| View Color Palette | `quantize_color.sbs` | `view_color_palette` | 3 / 1 / 1 |

### Generator

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| 3D Linear Gradient | `3d_gradient.sbs` | `3d_linear_gradient` | 1 / 1 / 6 |
| 3D Perlin Noise | `3d_perlin_noise.sbs` | `3D_perlin_noise` | 1 / 1 / 10 |
| 3D Perlin Noise Fractal | `3d_perlin_noise.sbs` | `3D_perlin_noise_fractal` | 1 / 1 / 15 |
| 3D Ridged Noise Fractal | `3d_perlin_noise.sbs` | `3D_ridged_noise_fractal` | 1 / 1 / 14 |
| 3D Simplex Noise | `3d_simplex_noise.sbs` | `3d_simplex_noise` | 1 / 1 / 2 |
| 3D Volume Mask | `3d_volume_mask.sbs` | `3d_volume_mask` | 1 / 1 / 8 |
| 3D Voronoi | `noise_voronoi.sbs` | `3d_voronoi` | 1 / 1 / 16 |
| 3D Voronoi Fractal | `noise_voronoi.sbs` | `3d_voronoi_fractal` | 1 / 1 / 22 |
| 3D Worley Noise | `3d_worley_noise.sbs` | `3D_worley_noise` | 1 / 1 / 8 |
| Alveolus | `pattern_alveolus.sbs` | `alveolus` | 0 / 1 / 4 |
| Anisotropic Noise | `noise_anisotropic_noise.sbs` | `anisotropic_noise` | 0 / 1 / 7 |
| Arc Pavement | `pattern_arc_pavement.sbs` | `arc_pavement` | 1 / 1 / 16 |
| Blue Noise Fast | `blue_noise.sbs` | `blue_noise_fast` | 0 / 1 / 1 |
| BnW Spots 1 | `noise_bnw_spots_1.sbs` | `bnw_spots_1` | 0 / 1 / 4 |
| BnW Spots 2 | `noise_bnw_spots_2.sbs` | `bnw_spots_2` | 0 / 1 / 3 |
| BnW Spots 3 | `noise_bnw_spots_3.sbs` | `bnw_spots_3` | 0 / 1 / 3 |
| Brick 1 | `pattern_brick_1.sbs` | `brick_1` | 0 / 1 / 4 |
| Brick 2 | `pattern_brick_2.sbs` | `brick_2` | 0 / 1 / 4 |
| Brick Generator | `pattern_brick_generator.sbs` | `brick_generator` | 0 / 1 / 9 |
| Cells 1 | `noise_cells_1.sbs` | `cells_1` | 0 / 1 / 3 |
| Cells 2 | `noise_cells_2.sbs` | `cells_2` | 0 / 1 / 5 |
| Cells 3 | `noise_cells_3.sbs` | `cells_3` | 0 / 1 / 5 |
| Cells 4 | `noise_cells_4.sbs` | `cells_4` | 1 / 1 / 5 |
| Checker 1 | `pattern_checker_1.sbs` | `checker_1` | 0 / 1 / 3 |
| Clouds 1 | `noise_clouds_1.sbs` | `clouds_1` | 0 / 1 / 3 |
| Clouds 2 | `noise_clouds_2.sbs` | `clouds_2` | 0 / 1 / 3 |
| Clouds 3 | `noise_clouds_3.sbs` | `clouds_3` | 0 / 1 / 3 |
| Creased | `noise_creased.sbs` | `creased` | 0 / 1 / 4 |
| Crystal 1 | `noise_crystal_1.sbs` | `crystal_1` | 0 / 1 / 3 |
| Crystal 2 | `noise_crystal_2.sbs` | `crystal_2` | 0 / 1 / 3 |
| Cube 3D | `pattern_cube_3d.sbs` | `cube_3d` | 0 / 1 / 4 |
| Cube 3D GBuffers | `pattern_cube_3d.sbs` | `cube_3d_gbuffers` | 0 / 4 / 4 |
| Directional Noise 1 | `noise_directional_noise_1.sbs` | `directional_noise_1` | 0 / 1 / 5 |
| Directional Noise 2 | `noise_directional_noise_2.sbs` | `directional_noise_2` | 0 / 1 / 5 |
| Directional Noise 3 | `noise_directional_noise_3.sbs` | `directional_noise_3` | 0 / 1 / 5 |
| Directional Noise 4 | `noise_directional_noise_4.sbs` | `directional_noise_4` | 0 / 1 / 5 |
| Directional Scratches | `noise_directional_scratches.sbs` | `directional_scratches` | 0 / 1 / 8 |
| Dirt 1 | `noise_dirt_1.sbs` | `dirt_1` | 0 / 1 / 3 |
| Dirt 2 | `noise_dirt_2.sbs` | `dirt_2` | 0 / 1 / 3 |
| Dirt 3 | `noise_dirt_3.sbs` | `dirt_3` | 0 / 1 / 3 |
| Dirt 4 | `noise_dirt_4.sbs` | `dirt_4` | 0 / 1 / 3 |
| Dirt 5 | `noise_dirt_5.sbs` | `dirt_5` | 0 / 1 / 3 |
| Dirt Gradient | `noise_dirt_gradient.sbs` | `dirt_gradient` | 0 / 1 / 2 |
| Fibers 1 | `pattern_fibers_1.sbs` | `fibers_1` | 0 / 1 / 2 |
| Fibers 2 | `pattern_fibers_2.sbs` | `fibers_2` | 0 / 1 / 2 |
| Fluid | `noise_fluid.sbs` | `fluid` | 0 / 1 / 5 |
| Fractal Sum 1 | `noise_fractal_sum_1.sbs` | `fractal_sum_1` | 0 / 1 / 1 |
| Fractal Sum 2 | `noise_fractal_sum_2.sbs` | `fractal_sum_2` | 0 / 1 / 1 |
| Fractal Sum 3 | `noise_fractal_sum_3.sbs` | `fractal_sum_3` | 0 / 1 / 1 |
| Fractal Sum 4 | `noise_fractal_sum_4.sbs` | `fractal_sum_4` | 0 / 1 / 1 |
| Fractal Sum Base | `noise_fractal_sum_base.sbs` | `fractal_sum_base_2` | 0 / 1 / 5 |
| Fur 1 | `noise_fur_1.sbs` | `fur_1` | 0 / 1 / 3 |
| Fur 2 | `noise_fur_2.sbs` | `fur_2` | 0 / 1 / 4 |
| Fur 3 | `noise_fur_3.sbs` | `fur_3` | 0 / 1 / 4 |
| Gaussian 1 | `pattern_gaussian_1.sbs` | `gaussian_1` | 0 / 1 / 2 |
| Gaussian 2 | `pattern_gaussian_2.sbs` | `gaussian_2` | 0 / 1 / 2 |
| Gaussian Noise | `noise_gaussian_noise.sbs` | `gaussian_noise` | 0 / 1 / 3 |
| Gaussian Spots 1 | `noise_gaussian_spots_1.sbs` | `gaussian_spots_1` | 0 / 1 / 3 |
| Gaussian Spots 2 | `noise_gaussian_spots_2.sbs` | `gaussian_spots_2` | 0 / 1 / 3 |
| Gradient Axial | `gradient_axial.sbs` | `gradient_axial` | 0 / 1 / 3 |
| Gradient Axial Reflected | `gradient_axial.sbs` | `gradient_axial_reflected` | 0 / 1 / 3 |
| Gradient Circular | `gradient_circular.sbs` | `gradient_circular` | 0 / 1 / 4 |
| Gradient Linear 1 | `gradient_linear_1.sbs` | `gradient_linear_1` | 0 / 1 / 2 |
| Gradient Linear 2 | `gradient_linear_2.sbs` | `gradient_linear_2` | 0 / 1 / 2 |
| Gradient Linear 3 | `gradient_linear_3.sbs` | `gradient_linear_3` | 0 / 1 / 3 |
| Gradient Radial | `gradient_radial.sbs` | `gradient_radial` | 0 / 1 / 4 |
| Grunge Concrete | `grunge_concrete.sbs` | `grunge_concrete` | 0 / 1 / 10 |
| Grunge Damas | `grunge_damas.sbs` | `grunge_damas` | 0 / 1 / 9 |
| Grunge Galvanic Large | `grunge_galvanic_large.sbs` | `grunge_galvanic_large` | 0 / 1 / 7 |
| Grunge Galvanic Small | `grunge_galvanic_small.sbs` | `grunge_galvanic_small` | 0 / 1 / 7 |
| Grunge Leaks | `grunge_leaks.sbs` | `grunge_leaks` | 0 / 1 / 8 |
| Grunge Leaky Paint | `grunge_leaky_paint.sbs` | `grunge_leaky_paint` | 0 / 1 / 8 |
| Grunge Map 001 | `noise_grunge_map_001.sbs` | `grunge_map_001` | 0 / 1 / 5 |
| Grunge Map 002 | `noise_grunge_map_002.sbs` | `grunge_map_002` | 0 / 1 / 5 |
| Grunge Map 003 | `noise_grunge_map_003.sbs` | `grunge_map_003` | 0 / 1 / 5 |
| Grunge Map 004 | `noise_grunge_map_004.sbs` | `grunge_map_004` | 0 / 1 / 5 |
| Grunge Map 005 | `noise_grunge_map_005.sbs` | `grunge_map_005` | 0 / 1 / 6 |
| Grunge Map 006 | `noise_grunge_map_006.sbs` | `grunge_map_006` | 0 / 1 / 5 |
| Grunge Map 007 | `noise_grunge_map_007.sbs` | `grunge_map_007` | 0 / 1 / 5 |
| Grunge Map 008 | `noise_grunge_map_008.sbs` | `grunge_map_008` | 0 / 1 / 5 |
| Grunge Map 009 | `noise_grunge_map_009.sbs` | `grunge_map_009` | 0 / 1 / 5 |
| Grunge Map 010 | `noise_grunge_map_010.sbs` | `grunge_map_010` | 0 / 1 / 6 |
| Grunge Map 011 | `noise_grunge_map_011.sbs` | `grunge_map_011` | 0 / 1 / 6 |
| Grunge Map 012 | `noise_grunge_map_012.sbs` | `grunge_map_012` | 0 / 1 / 5 |
| Grunge Map 013 | `noise_grunge_map_013.sbs` | `grunge_map_013` | 0 / 1 / 5 |
| Grunge Map 014 | `noise_grunge_map_014.sbs` | `grunge_map_014` | 0 / 1 / 5 |
| Grunge Map 015 | `noise_grunge_map_015.sbs` | `grunge_map_015` | 0 / 1 / 5 |
| Grunge Rough Dirty | `grunge_rough_dirty.sbs` | `grunge_rough_dirty` | 0 / 1 / 8 |
| Grunge Rust Fine | `grunge_rust_fine.sbs` | `grunge_rust_fine` | 0 / 1 / 9 |
| Grunge Scratches Dirty | `grunge_scratches_dirty.sbs` | `grunge_scratches_dirty` | 0 / 1 / 6 |
| Grunge Scratches Fine | `grunge_scratches_fine.sbs` | `grunge_scratches_fine` | 0 / 1 / 7 |
| Grunge Scratches Rough | `grunge_scratches_rough.sbs` | `grunge_scratches_rough` | 0 / 1 / 17 |
| Grunge Shavings | `grunge_shavings.sbs` | `grunge_shavings` | 0 / 1 / 8 |
| Grunge Splashes Dusty | `grunge_splashes_dusty.sbs` | `grunge_splashes_dusty` | 0 / 1 / 8 |
| Grunge Spots | `grunge_spots.sbs` | `grunge_spots` | 0 / 1 / 7 |
| Grunge Spots Dirty | `grunge_spots_dirty.sbs` | `grunge_spots_dirty` | 0 / 1 / 6 |
| Height Extrude | `height_extrude.sbs` | `height_extrude` | 1 / 2 / 7 |
| Liquid | `noise_liquid.sbs` | `liquid` | 0 / 1 / 4 |
| Mesh 1 | `pattern_mesh_1.sbs` | `mesh_1` | 0 / 1 / 3 |
| Mesh 2 | `pattern_mesh_2.sbs` | `mesh_2` | 0 / 1 / 3 |
| Messy Fibers 1 | `noise_messy_fibers_1.sbs` | `messy_fibers_1` | 0 / 1 / 6 |
| Messy Fibers 2 | `noise_messy_fibers_2.sbs` | `messy_fibers_2` | 0 / 1 / 6 |
| Messy Fibers 3 | `noise_messy_fibers_3.sbs` | `messy_fibers_3` | 0 / 1 / 6 |
| Microscope View | `noise_microscope_view.sbs` | `microscope_view` | 0 / 1 / 4 |
| Moisture Noise | `noise_moisture_noise.sbs` | `moisture_noise` | 0 / 1 / 7 |
| Normal Color | `normal_color.sbs` | `normal_color` | 0 / 1 / 3 |
| Panorama Shape | `panorama_shape.sbs` | `panorama_shape` | 1 / 1 / 13 |
| Perlin Noise | `noise_perlin_noise.sbs` | `perlin_noise` | 0 / 1 / 3 |
| Plasma | `noise_plasma.sbs` | `plasma` | 0 / 1 / 3 |
| Polygon 1 | `pattern_polygon_1.sbs` | `polygon_1` | 0 / 1 / 11 |
| Polygon 2 | `pattern_polygon_2.sbs` | `polygon_2` | 0 / 1 / 9 |
| RT Caustics Color | `rt_caustics.sbs` | `rt_caustics_color` | 1 / 1 / 11 |
| RT Caustics Grayscale | `rt_caustics.sbs` | `rt_caustics_grayscale` | 1 / 1 / 9 |
| Scratches Generator | `pattern_scratches_generator.sbs` | `scratches_generator` | 0 / 1 / 17 |
| Scratches Generator Normal | `pattern_scratches_generator.sbs` | `scratches_generator_normal` | 0 / 2 / 19 |
| Shape | `pattern_shape.sbs` | `shape` | 0 / 1 / 9 |
| Shape Extrude | `shape_extrude.sbs` | `shape_extrude_2` | 3 / 1 / 13 |
| Shape Mapper | `shape_mapper.sbs` | `shape_mapper` | 1 / 1 / 9 |
| Shape Splatter | `shape_splatter.sbs` | `shape_splatter` | 17 / 3 / 42 |
| Shape Splatter Blend Color | `shape_splatter.sbs` | `shape_splatter_blend_color` | 12 / 1 / 8 |
| Shape Splatter Blend Grayscale | `shape_splatter.sbs` | `shape_splatter_blend` | 12 / 1 / 4 |
| Shape Splatter Data Extract | `shape_splatter.sbs` | `shape_splatter_data_extract` | 2 / 7 / 0 |
| Shape Splatter to Mask | `shape_splatter.sbs` | `shape_splatter_to_mask` | 1 / 1 / 4 |
| Splatter | `splatter.sbs` | `splatter` | 1 / 1 / 19 |
| Splatter Circular Color | `pattern_splatter_circular.sbs` | `splatter_circular_color` | 7 / 1 / 48 |
| Splatter Circular Grayscale | `pattern_splatter_circular.sbs` | `splatter_circular` | 7 / 1 / 48 |
| Splatter Color | `splatter_color.sbs` | `splatter_color` | 2 / 1 / 19 |
| Star | `pattern_star.sbs` | `star` | 0 / 1 / 2 |
| Starburst | `starburst.sbs` | `starburst` | 0 / 1 / 7 |
| Stripes | `pattern_stripes.sbs` | `stripes` | 0 / 1 / 7 |
| Tile Generator Color | `pattern_tile_generator.sbs` | `tile_generator_color` | 7 / 1 / 46 |
| Tile Generator Grayscale | `pattern_tile_generator.sbs` | `tile_generator` | 7 / 1 / 44 |
| Tile Random 2 | `pattern_tile_random_2.sbs` | `tile_random_2` | 5 / 2 / 37 |
| Tile Random Color | `pattern_tile_random.sbs` | `tile_random_color` | 2 / 1 / 36 |
| Tile Random Grayscale | `pattern_tile_random.sbs` | `tile_random` | 2 / 1 / 35 |
| Tile Sampler Color | `pattern_tile_sampler.sbs` | `tile_sampler_color` | 14 / 1 / 47 |
| Tile Sampler Grayscale | `pattern_tile_sampler.sbs` | `tile_sampler` | 14 / 1 / 47 |
| Triangle Grid Color | `pattern_triangle_grid.sbs` | `triangle_grid_color` | 3 / 1 / 24 |
| Triangle Grid Grayscale | `pattern_triangle_grid.sbs` | `triangle_grid_grayscale` | 3 / 1 / 24 |
| Voronoi | `noise_voronoi.sbs` | `voronoi` | 0 / 1 / 16 |
| Voronoi Fractal | `noise_voronoi.sbs` | `voronoi_fractal` | 0 / 1 / 22 |
| Waveform 1 | `waveform_1.sbs` | `waveform_1` | 0 / 1 / 6 |
| Weave 1 | `pattern_weave_1.sbs` | `weave_1` | 0 / 1 / 3 |
| Weave 2 | `pattern_weave_2.sbs` | `weave_2` | 0 / 1 / 4 |
| Weave Generator | `pattern_weave_generator.sbs` | `weave_generator` | 0 / 4 / 6 |
| White Noise Fast | `white_noise.sbs` | `white_noise_fast` | 0 / 1 / 0 |

### Material Filter

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| AO Cancellation | `ao_cancel.sbs` | `ao_cancel` | 2 / 1 / 2 |
| Atlas Scatter | `atlas_scatter.sbs` | `atlas_scatter` | 18 / 7 / 55 |
| Atlas Splitter | `atlas_spliter.sbs` | `atlas_spliter` | 8 / 9 / 23 |
| Base Color 2 Inputs | `mesh_adaptive_base_color.sbs` | `base_color_2_inputs` | 2 / 1 / 3 |
| Base Color 4  Inputs | `mesh_adaptive_base_color.sbs` | `base_color_4_inputs` | 2 / 1 / 5 |
| Base Color 8 Inputs | `mesh_adaptive_base_color.sbs` | `base_color_8_inputs` | 2 / 1 / 9 |
| Base Material | `pbr_base_material.sbs` | `pbr_base_material` | 10 / 9 / 26 |
| BaseColor/Metallic/Roughness converter | `pbr_converter.sbs` | `basecolor_metallic_roughness_converter` | 5 / 9 / 2 |
| Bitmap to Material Light | `bitmaptomaterial_2_light.sbs` | `Bitmap2Material_2_Light` | 2 / 8 / 38 |
| Clone Patch Color | `clone_patch.sbs` | `clone_patch` | 1 / 2 / 11 |
| Clone Patch Grayscale | `clone_patch.sbs` | `clone_patch_grayscale` | 1 / 2 / 10 |
| Color Equalizer | `color_equalizer.sbs` | `color_equalizer` | 2 / 2 / 14 |
| Crop Color | `crop.sbs` | `crop` | 1 / 2 / 8 |
| Crop Grayscale | `crop.sbs` | `crop_grayscale` | 1 / 2 / 6 |
| Details to Baked Maps | `details_to_baked_maps.sbs` | `details_to_baked_maps` | 4 / 3 / 6 |
| Height Blend | `height_blend.sbs` | `height_blend` | 3 / 2 / 4 |
| Material Adjustment Blend | `material_adjustment_blend.sbs` | `material_adjustment_blend` | 14 / 12 / 69 |
| Material Blend | `material_blend.sbs` | `material_blend` | 26 / 12 / 39 |
| Material Clone Patch | `clone_patch.sbs` | `material_clone_patch` | 15 / 18 / 29 |
| Material Color Blend | `material_color_blend.sbs` | `material_color_blend` | 14 / 12 / 54 |
| Material Crop | `crop.sbs` | `material_crop` | 15 / 16 / 20 |
| Material Height Blend | `material_height_blend.sbs` | `material_height_blend` | 24 / 12 / 17 |
| Material Switch | `material_switch.sbs` | `material_switch` | 24 / 12 / 13 |
| Material Transform | `material_transform.sbs` | `material_transform` | 12 / 12 / 16 |
| Mesh Warper | `mesh_warper.sbs` | `mesh_warper` | 4 / 3 / 2 |
| Multiangle to Albedo | `multiangle_to_albedo.sbs` | `multiangle_to_albedo` | 8 / 1 / 1 |
| Multiangle to Normal | `multiangle_to_normal.sbs` | `multiangle_to_normal` | 8 / 1 / 5 |
| Multiclone Patch Color | `clone_patch.sbs` | `multi_clone_patch` | 8 / 9 / 12 |
| Multiclone Patch Grayscale | `clone_patch.sbs` | `multi_clone_patch_grayscale` | 8 / 9 / 11 |
| Multicolor Equalizer | `color_equalizer.sbs` | `multi_color_equalizer` | 9 / 8 / 15 |
| Multicrop Color | `crop.sbs` | `multi_crop` | 8 / 9 / 7 |
| Multicrop Grayscale | `crop.sbs` | `multi_crop_grayscale` | 8 / 9 / 6 |
| Multimaterial Blend | `multi_material_blend.sbs` | `multi_material_blend` | 193 / 12 / 59 |
| PBR Albedo Safe Color | `pbr_albedo_safe_color.sbs` | `pbr_albedo_safe_color` | 2 / 1 / 2 |
| PBR BaseColor / Metallic Validate | `pbr_basecolor_metallic_validate.sbs` | `pbr_basecolor_metallic_validate_2` | 2 / 1 / 4 |
| PBR Dielectric F0 | `pbr_dielectric_F0.sbs` | `pbr_dielectric_F0` | 0 / 1 / 4 |
| PBR Metal Reflectance | `pbr_metal_reflectance.sbs` | `pbr_metal_reflectance` | 0 / 1 / 1 |
| PBR Render | `pbr_render2.sbs` | `PBR_render` | 17 / 6 / 66 |
| PBR Render Mapping Color | `pbr_render2.sbs` | `PBR_render_mapping_color` | 2 / 1 / 1 |
| PBR Render Mapping Grayscale | `pbr_render2.sbs` | `PBR_render_mapping_grayscale` | 2 / 1 / 1 |
| Season Filter | `season_filter.sbs` | `season_filter` | 10 / 9 / 36 |
| Smart Auto Tile | `smart_auto_tile.sbs` | `smart_auto_tile` | 4 / 4 / 17 |
| Snow Cover | `me_snow_cover.sbs` | `snow_cover` | 10 / 9 / 11 |
| Water Level | `me_water_level.sbs` | `water_level` | 10 / 10 / 19 |
| Wood Weathering | `wood_weathering.sbs` | `wood_weathering` | 7 / 4 / 16 |

### Material Filters

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Tileable Material to Mesh Material | `tileable_material_to_mesh_material.sbs` | `tileable_material_to_mesh_material` | 5 / 2 / 4 |

### Mesh Adaptive

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| 3D Planar Projection Color | `3d_planar_projection.sbs` | `3d_planar_projection_color` | 3 / 1 / 11 |
| 3D Planar Projection Grayscale | `3d_planar_projection.sbs` | `3d_planar_projection` | 3 / 1 / 11 |
| Bottom To Top | `mg_bottom_to_top.sbs` | `mg_bottom_to_top` | 3 / 1 / 3 |
| Cloth Wear | `mg_cloth_wear.sbs` | `mg_cloth_wear` | 3 / 1 / 2 |
| Cracks Weathering | `cracks_weathering_material.sbs` | `cracks_weathering` | 12 / 9 / 21 |
| Dirt | `mg_dirt.sbs` | `mg_dirt` | 6 / 1 / 8 |
| Dripping Rust | `mg_dripping_rust.sbs` | `mg_dripping_rust` | 4 / 1 / 6 |
| Dust | `mg_dust.sbs` | `mg_dust` | 4 / 1 / 5 |
| Edge Blur | `mg_edge_blur.sbs` | `mg_edge_blur` | 2 / 1 / 3 |
| Edge Damages | `mg_edge_damages.sbs` | `mg_edge_damages` | 3 / 1 / 3 |
| Edge Dirt | `mg_edge_dirt.sbs` | `mg_edge_dirt` | 3 / 1 / 4 |
| Edge Notch | `mg_edge_notch.sbs` | `mg_edge_notch` | 2 / 1 / 2 |
| Edge Select | `mg_edge_select.sbs` | `mg_edge_select` | 2 / 1 / 8 |
| Edge Speckle | `mg_edge_speckle.sbs` | `mg_edge_speckle` | 3 / 1 / 5 |
| Edge Wear | `mg_edge_wear.sbs` | `mg_edge_wear` | 2 / 1 / 5 |
| Fabric Weathering | `fabric_weathering_material.sbs` | `fabric_weathering` | 12 / 9 / 30 |
| Fiber Glass Edge Wear | `mg_fiber_glass_edge_wear.sbs` | `mg_fiber_glass_edge_wear` | 6 / 1 / 9 |
| Grease | `mg_grease.sbs` | `mg_grease` | 3 / 1 / 4 |
| Ground Dirt | `mg_ground_dirt.sbs` | `mg_ground_dirt` | 2 / 1 / 3 |
| Leaks | `mg_leaks.sbs` | `mg_leaks` | 6 / 1 / 6 |
| Leather Wear | `mg_leather_wear.sbs` | `mg_leather_wear` | 4 / 1 / 6 |
| Leather Weathering | `leather_weathering_material.sbs` | `leather_weathering` | 12 / 9 / 31 |
| Light | `mg_light.sbs` | `mg_light` | 1 / 1 / 4 |
| Mask Builder | `mg_mask_builder.sbs` | `mg_mask_builder_2` | 8 / 1 / 49 |
| Material Mesh Data Blender | `material_mesh_data_blender.sbs` | `material_mesh_data_blender` | 15 / 9 / 37 |
| Material Selector | `material_selector.sbs` | `material_selector` | 1 / 1 / 35 |
| Mesh Data Combiner | `mesh_data_combiner.sbs` | `mesh_data_combiner` | 11 / 11 / 11 |
| Metal Edge Wear | `mg_metal_edge_wear.sbs` | `mg_metal_edge_wear` | 6 / 1 / 10 |
| Metal Weathering | `painted_metal_weathering_material.sbs` | `painted_metal_weathering` | 12 / 9 / 35 |
| Moss Weathering | `moss_weathering_material.sbs` | `moss_weathering` | 12 / 9 / 21 |
| Paint Wear | `mg_paint_wear.sbs` | `mg_paint_wear` | 4 / 1 / 6 |
| Rock Weathering | `rock_weathering_material.sbs` | `rock_weathering` | 13 / 9 / 31 |
| Rust Weathering | `rust_weathering_material.sbs` | `rust_weathering` | 13 / 9 / 26 |
| Selective Dirt | `mg_selective_dirt.sbs` | `mg_selective_dirt` | 3 / 1 / 4 |
| Sun Bleach | `mg_sun_bleach.sbs` | `mg_sun_bleach` | 3 / 1 / 3 |
| Surface Brush | `mg_surface_brush.sbs` | `mg_surface_brush` | 5 / 1 / 7 |
| Triplanar Color | `triplanar.sbs` | `triplanar_3` | 5 / 1 / 17 |
| Triplanar Grayscale | `triplanar.sbs` | `triplanar_grayscale_3` | 5 / 1 / 17 |

### PBR Materials/Bricks

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Bricks 001 | `materials/pbr/bricks_001.sbs` | `bricks_001` | 0 / 9 / 27 |
| Bricks 005 | `materials/pbr/bricks_005.sbs` | `bricks_005` | 0 / 9 / 24 |

### PBR Materials/Concrete

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Concrete 002 | `materials/pbr/concrete_002.sbs` | `concrete_002` | 0 / 9 / 24 |
| Concrete 006 | `materials/pbr/concrete_006.sbs` | `concrete_006` | 0 / 9 / 27 |
| Concrete 010 | `materials/pbr/concrete_010.sbs` | `concrete_010` | 0 / 9 / 22 |
| Concrete 011 | `materials/pbr/concrete_011.sbs` | `concrete_011` | 0 / 9 / 22 |
| Concrete 044 | `materials/pbr/concrete_044.sbs` | `concrete_044` | 0 / 9 / 23 |
| Concrete 070 | `materials/pbr/concrete_070.sbs` | `concrete_070` | 0 / 9 / 20 |
| Rough concrete with lines | `materials/pbr/rough_concrete_with_lines.sbs` | `rough_concrete_with_lines` | 0 / 9 / 21 |

### PBR Materials/Fabric

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Fabric 002 | `materials/pbr/fabric_002.sbs` | `fabric_002` | 0 / 9 / 32 |
| Fabric 009 | `materials/pbr/fabric_009.sbs` | `fabric_009` | 0 / 9 / 23 |
| Fabric 025 | `materials/pbr/fabric_025.sbs` | `fabric_025` | 0 / 9 / 26 |

### PBR Materials/Ground

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Gravel | `materials/pbr/gravel.sbs` | `gravel` | 0 / 9 / 21 |

### PBR Materials/Metal

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Metal 002 | `materials/pbr/metal_002.sbs` | `metal_002` | 0 / 9 / 28 |
| Metal 003 | `materials/pbr/metal_003.sbs` | `metal_003` | 0 / 9 / 21 |
| Metal 006 | `materials/pbr/metal_006.sbs` | `metal_006` | 0 / 9 / 23 |
| Metal plate 001 | `materials/pbr/metal_plate_001.sbs` | `metal_plate_001` | 0 / 9 / 26 |
| Metal plate 004 | `materials/pbr/metal_plate_004.sbs` | `metal_plate_004` | 0 / 9 / 29 |

### PBR Materials/Paper

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Cardboard 001 | `materials/pbr/cardboard_001.sbs` | `cardboard_001` | 0 / 9 / 25 |

### PBR Materials/Paper

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Paper 005 | `materials/pbr/paper_005.sbs` | `paper_005` | 0 / 10 / 24 |

### PBR Materials/Tiles

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Tiles 002 | `materials/pbr/tiles_002.sbs` | `tiles_002` | 0 / 9 / 23 |
| Tiles 008 | `materials/pbr/tiles_008.sbs` | `tiles_008` | 0 / 9 / 27 |
| Tiles 011 | `materials/pbr/tiles_011.sbs` | `tiles_011` | 0 / 9 / 23 |
| Tiles 025 | `materials/pbr/tiles_025.sbs` | `tiles_025` | 0 / 9 / 25 |

### PBR Materials/Wood

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Old painted planks | `materials/pbr/old_painted_planks.sbs` | `old_painted_planks` | 0 / 9 / 25 |
| Wood american cherry | `materials/pbr/wood_american_cherry.sbs` | `wood_american_cherry` | 0 / 9 / 22 |

### Splines & Paths

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Mask to Paths | `paths_tools.sbs` | `mask_to_paths` | 1 / 2 / 5 |
| Path 2D Transform | `paths_tools.sbs` | `2dtransform_path` | 1 / 1 / 2 |
| Paths Polygon | `paths_tools.sbs` | `paths_polygon` | 0 / 1 / 1 |
| Paths Select | `paths_tools.sbs` | `select_path` | 1 / 1 / 4 |
| Paths to Spline | `paths_tools.sbs` | `path_to_spline` | 1 / 3 / 1 |
| Paths Vertex Processor | `paths_tools.sbs` | `vertex_processor` | 9 / 1 / 4 |
| Paths Vertex Processor Simple | `paths_tools.sbs` | `vertex_processor_simple` | 5 / 1 / 2 |
| Paths Warp | `paths_tools.sbs` | `paths_warp` | 2 / 1 / 2 |
| Point List | `spline_tools.sbs` | `point_list` | 3 / 3 / 29 |
| Preview Paths | `paths_tools.sbs` | `paths_trace` | 2 / 1 / 3 |
| Quad Transform on Path | `paths_tools.sbs` | `quad_transform_path` | 1 / 1 / 4 |
| Scatter on Spline Color | `spline_tools.sbs` | `scatter_on_spline_color` | 15 / 1 / 78 |
| Scatter on Spline Grayscale | `spline_tools.sbs` | `scatter_on_spline_grayscale` | 15 / 1 / 70 |
| Spline (Cubic) | `spline_tools.sbs` | `spline_cubic` | 4 / 4 / 24 |
| Spline (Poly Quadratic) | `spline_tools.sbs` | `spline_poly_quadratic` | 7 / 4 / 46 |
| Spline 2D Transform | `spline_tools.sbs` | `spline_2dtransform` | 4 / 4 / 8 |
| Spline Append | `spline_tools.sbs` | `spline_append` | 8 / 4 / 8 |
| Spline Bridge (2 Splines) | `spline_tools.sbs` | `spline_bridge_2_splines` | 12 / 4 / 20 |
| Spline Bridge (List) | `spline_tools.sbs` | `spline_bridge_list` | 4 / 4 / 15 |
| Spline Bridge Mapper Color | `spline_tools.sbs` | `spline_bridge_mapper_color` | 5 / 4 / 6 |
| Spline Bridge Mapper Grayscale | `spline_tools.sbs` | `spline_bridge_mapper_grayscale` | 5 / 4 / 5 |
| Spline Circle | `spline_tools.sbs` | `spline_circle` | 4 / 4 / 22 |
| Spline Fill | `spline_tools.sbs` | `spline_fill` | 4 / 1 / 2 |
| Spline Flow Mapper | `spline_tools.sbs` | `spline_flow_mapper` | 5 / 1 / 15 |
| Spline Mapper Color | `spline_tools.sbs` | `spline_mapper_color` | 7 / 4 / 23 |
| Spline Mapper Grayscale | `spline_tools.sbs` | `spline_mapper_grayscale` | 7 / 4 / 22 |
| Spline Merge List | `spline_tools.sbs` | `spline_merge_list` | 4 / 4 / 6 |
| Spline Render | `spline_tools.sbs` | `spline_render` | 4 / 1 / 23 |
| Spline Sample Height | `spline_tools.sbs` | `spline_sample_height` | 5 / 4 / 8 |
| Spline Sample Thickness | `spline_tools.sbs` | `spline_sample_thickness` | 5 / 4 / 8 |
| Spline Select | `spline_tools.sbs` | `spline_select` | 4 / 4 / 11 |
| Spline Warp | `spline_tools.sbs` | `spline_warp` | 7 / 4 / 15 |
| UV Mapper Color | `uv_mapper.sbs` | `uv_mapper_color` | 2 / 1 / 1 |
| UV Mapper Grayscale | `uv_mapper.sbs` | `uv_mapper_grayscale` | 2 / 1 / 0 |

### 未标注分类

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Clamp (deprecated) | `glow.sbs` | `clamp` | 1 / 1 / 3 |
| hemisphere | `pattern_shape.sbs` | `hemisphere` | 0 / 1 / 4 |
| hotspot | `pbr_render.sbs` | `hotspot` | 2 / 4 / 0 |
| post_effects | `pbr_render.sbs` | `post_effects` | 5 / 1 / 29 |
| post_effects | `pbr_render2.sbs` | `post_effects` | 5 / 1 / 30 |
| Spot Emboss | `spot_emboss.sbs` | `spot_emboss` | 2 / 1 / 5 |

## 函数图资源

### Function

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| Average Float1 | `functions.sbs` | `Functions/Math/average_float1` | 2 / 1 / 0 |
| Average Float2 | `functions.sbs` | `Functions/Math/average_float2` | 2 / 1 / 0 |
| Average Float3 | `functions.sbs` | `Functions/Math/average_float3` | 2 / 1 / 0 |
| Average Float4 | `functions.sbs` | `Functions/Math/average_float4` | 2 / 1 / 0 |
| Carthesian to Polar | `functions.sbs` | `Functions/Transforms/carthesian_to_polar` | 1 / 1 / 0 |
| Cross Product Vec2 | `functions.sbs` | `Functions/Math/cross_product_vec2` | 2 / 1 / 0 |
| Matrix Invert | `functions.sbs` | `Functions/Transforms/matrix_invert` | 1 / 1 / 0 |
| Orthogonal Vec2 | `functions.sbs` | `Functions/Math/orthogonal_vec2` | 1 / 1 / 0 |
| Polar To Cartesian | `functions.sbs` | `Functions/Transforms/polar_to_carthesian` | 1 / 1 / 0 |

### 未标注分类

| 显示名 | package | resource_id | 输入 / 输出 / 参数数 |
|---|---|---|---|
| 2 Pi | `functions.sbs` | `Functions/Math/2Pi` | 0 / 1 / 0 |
| 3d_texture_light_shadow | `3d_texture_render.sbs` | `functions/3d_texture_light_shadow` | 4 / 1 / 0 |
| [-1, 1] to [0,1] | `functions.sbs` | `Functions/Ranges/[-1_1]_to_[0_1]` | 1 / 1 / 0 |
| [0, 1] to [-1, 1] | `functions.sbs` | `Functions/Ranges/[0_1]_to_[-1_1]` | 1 / 1 / 0 |
| [0, 1] to [1, 0] | `functions.sbs` | `Functions/Ranges/[0_1]_to_[1_0]` | 1 / 1 / 0 |
| [0,1] to [0,1,0] | `functions.sbs` | `Functions/Ranges/[0,1]_to_[0,1,0]` | 1 / 1 / 0 |
| [a,b] to [0,1] | `functions.sbs` | `Functions/Ranges/[a,b]_to_[0,1]` | 3 / 1 / 0 |
| ACEScg to Linear sRGB | `functions.sbs` | `Functions/colorValues/acescg_to_linear_srgb` | 1 / 1 / 0 |
| acos | `functions.sbs` | `Functions/Math/Trigo/acos` | 1 / 1 / 0 |
| asin | `functions.sbs` | `Functions/Math/Trigo/asin` | 1 / 1 / 0 |
| Boolean to Float1 | `functions.sbs` | `Functions/typeConverters/booleanToFloat1` | 1 / 1 / 0 |
| Clamp | `functions.sbs` | `Functions/Math/clamp` | 3 / 1 / 0 |
| clamp_float2 | `pattern_triangle_grid.sbs` | `functions/clamp_float2` | 3 / 1 / 0 |
| Cross Product | `functions.sbs` | `Functions/Math/cross_product` | 2 / 1 / 0 |
| Curve | `functions.sbs` | `Functions/Math/Curve_Function` | 2 / 1 / 0 |
| Degrees to Radians | `functions.sbs` | `Functions/Math/Trigo/deg_to_rad` | 1 / 1 / 0 |
| Degrees to Turns | `functions.sbs` | `Functions/Random/Degrees_to_Turn` | 1 / 1 / 0 |
| Direction To Normal | `functions.sbs` | `Functions/colorValues/directionToNormal` | 3 / 1 / 0 |
| Directional Offset | `functions.sbs` | `Functions/Transforms/Directional_Offset` | 2 / 1 / 0 |
| disorder | `functions.sbs` | `Functions/Various/disorder` | 2 / 1 / 0 |
| Distance Float2 | `functions.sbs` | `Functions/Math/distance_vec2` | 2 / 1 / 0 |
| Distance Float3 | `functions.sbs` | `Functions/Math/distance_vec3` | 2 / 1 / 0 |
| Ease In Circ | `functions.sbs` | `Functions/easings/circ/ease_in_circ` | 1 / 1 / 0 |
| Ease In Cubic | `functions.sbs` | `Functions/easings/cubic/ease_in_cubic` | 1 / 1 / 0 |
| Ease In Expo | `functions.sbs` | `Functions/easings/expo/ease_in_expo` | 1 / 1 / 0 |
| Ease In Out Circ | `functions.sbs` | `Functions/easings/circ/ease_in_out_circ` | 1 / 1 / 0 |
| Ease In Out Cubic | `functions.sbs` | `Functions/easings/cubic/ease_in_out_cubic` | 1 / 1 / 0 |
| Ease In Out Expo | `functions.sbs` | `Functions/easings/expo/ease_in_out_expo` | 1 / 1 / 0 |
| Ease In Out Quad | `functions.sbs` | `Functions/easings/quad/ease_in_out_quad` | 1 / 1 / 0 |
| Ease In Out Quart | `functions.sbs` | `Functions/easings/quart/ease_in_out_quart` | 1 / 1 / 0 |
| Ease In Out Quint | `functions.sbs` | `Functions/easings/quint/ease_in_out_quint` | 1 / 1 / 0 |
| Ease In Out Sine | `functions.sbs` | `Functions/easings/sine/ease_in_out_sine` | 1 / 1 / 0 |
| Ease In Quad | `functions.sbs` | `Functions/easings/quad/ease_in_quad` | 1 / 1 / 0 |
| Ease In Quart | `functions.sbs` | `Functions/easings/quart/ease_in_quart` | 1 / 1 / 0 |
| Ease In Quint | `functions.sbs` | `Functions/easings/quint/ease_in_quint` | 1 / 1 / 0 |
| Ease In Sine | `functions.sbs` | `Functions/easings/sine/ease_in_sine` | 1 / 1 / 0 |
| Ease Out Circ | `functions.sbs` | `Functions/easings/circ/ease_out_circ` | 1 / 1 / 0 |
| Ease Out Cubic | `functions.sbs` | `Functions/easings/cubic/ease_out_cubic` | 1 / 1 / 0 |
| Ease Out Expo | `functions.sbs` | `Functions/easings/expo/ease_out_expo` | 1 / 1 / 0 |
| Ease Out Quad | `functions.sbs` | `Functions/easings/quad/ease_out_quad` | 1 / 1 / 0 |
| Ease Out Quart | `functions.sbs` | `Functions/easings/quart/ease_out_quart` | 1 / 1 / 0 |
| Ease Out Quint | `functions.sbs` | `Functions/easings/quint/ease_out_quint` | 1 / 1 / 0 |
| Ease Out Sine | `functions.sbs` | `Functions/easings/sine/ease_out_sine` | 1 / 1 / 0 |
| Equality Boolean | `functions.sbs` | `Functions/Math/Equality_Boolean` | 2 / 1 / 0 |
| Equality Float2 | `functions.sbs` | `Functions/Math/Equality_Float2` | 2 / 1 / 0 |
| Equality Float3 | `functions.sbs` | `Functions/Math/Equality_Float3` | 2 / 1 / 0 |
| Equality Float4 | `functions.sbs` | `Functions/Math/Equality_Float4` | 2 / 1 / 0 |
| Even Count | `functions.sbs` | `Functions/Math/Parity/EvenCount` | 1 / 1 / 0 |
| Fmod | `functions.sbs` | `Functions/Math/fmod` | 2 / 1 / 0 |
| Frac | `functions.sbs` | `Functions/Math/frac` | 1 / 1 / 0 |
| Global Random | `functions.sbs` | `Functions/Random/GlobalRandom` | 2 / 1 / 0 |
| HCL to RGB | `functions.sbs` | `Functions/colorValues/HCLtoRGB` | 1 / 1 / 0 |
| Height Balance | `functions.sbs` | `Functions/Ranges/Height_Balance_Fn` | 1 / 1 / 0 |
| HSI to RGB | `functions.sbs` | `Functions/colorValues/HSItoRGB` | 1 / 1 / 0 |
| HSL Offset | `functions.sbs` | `Functions/colorValues/hsl_offset` | 4 / 1 / 0 |
| HSL to RGB | `functions.sbs` | `Functions/colorValues/HSLtoRGB` | 1 / 1 / 0 |
| HSV to RGB | `functions.sbs` | `Functions/colorValues/HSVtoRGB` | 1 / 1 / 0 |
| Length Float2 | `functions.sbs` | `Functions/Math/length_vec2` | 1 / 1 / 0 |
| Length Float3 | `functions.sbs` | `Functions/Math/length_vec3` | 1 / 1 / 0 |
| Linear sRGB to ACEScg | `functions.sbs` | `Functions/colorValues/linear_srgb_to_acescg` | 1 / 1 / 0 |
| Linear to sRGB | `functions.sbs` | `Functions/colorValues/linear_to_sRGB_rgb` | 1 / 1 / 0 |
| Linear to sRGB (luminance) | `functions.sbs` | `Functions/colorValues/linear_to_sRGB_luminance` | 1 / 1 / 0 |
| Matrix Multiply | `functions.sbs` | `Functions/Transforms/MatrixMultiply` | 2 / 1 / 0 |
| Merge Float3 | `functions.sbs` | `Functions/Math/merge_float3` | 3 / 1 / 0 |
| Merge Float4 | `functions.sbs` | `Functions/Math/merge_float4` | 4 / 1 / 0 |
| Non-Square Expansion UV Scale | `functions.sbs` | `Functions/Various/non_square_expansion_uv_scale` | 2 / 1 / 0 |
| Non-Square Output Size | `functions.sbs` | `Functions/Various/non_square_output_size` | 3 / 1 / 0 |
| Normal Distribution | `functions.sbs` | `Functions/Random/normal_distribution` | 2 / 1 / 0 |
| Normalize Vec2 | `functions.sbs` | `Functions/Math/normalize_vec2` | 1 / 1 / 0 |
| Normalize Vec3 | `functions.sbs` | `Functions/Math/normalize_vec3` | 1 / 1 / 0 |
| Normalize Vec4 | `functions.sbs` | `Functions/Math/normalize_vec4` | 1 / 1 / 0 |
| Not Equal Boolean | `functions.sbs` | `Functions/Math/NotEqual_Boolean` | 2 / 1 / 0 |
| Not Equal Float2 | `functions.sbs` | `Functions/Math/NotEqual_Float2` | 2 / 1 / 0 |
| Not Equal Float3 | `functions.sbs` | `Functions/Math/NotEqual_Float3` | 2 / 1 / 0 |
| Not Equal Float4 | `functions.sbs` | `Functions/Math/NotEqual_Float4` | 2 / 1 / 0 |
| Odd Count | `functions.sbs` | `Functions/Math/Parity/OddCount` | 1 / 1 / 0 |
| One Minus | `functions.sbs` | `Functions/Math/oneminus` | 1 / 1 / 0 |
| Parity Test | `functions.sbs` | `Functions/Math/Parity/ParityTest` | 1 / 1 / 0 |
| perlin_noise_function | `3d_perlin_noise.sbs` | `perlin_noise_function` | 3 / 1 / 0 |
| Pi | `functions.sbs` | `Functions/Math/Pi` | 0 / 1 / 0 |
| Random Color | `functions.sbs` | `Functions/colorValues/Random_Color` | 2 / 1 / 0 |
| Random Discrete [A, B] | `functions.sbs` | `Functions/Random/Discrete_[A,B]` | 3 / 1 / 0 |
| Random Luminosity | `functions.sbs` | `Functions/colorValues/Random_Luminosity` | 2 / 1 / 0 |
| Random Uniform [-1, 1[ | `functions.sbs` | `Functions/Random/Uniform_[-1,1[` | 0 / 1 / 0 |
| Random Uniform [A, B[ | `functions.sbs` | `Functions/Random/Uniform_[A,B[` | 2 / 1 / 0 |
| Random Uniform Float2 [A,B[ | `functions.sbs` | `Functions/Random/Uniform_F2_[A,B[` | 2 / 1 / 0 |
| Random Uniform Float3 [A,B[ | `functions.sbs` | `Functions/Random/Uniform_F3_[A,B[` | 2 / 1 / 0 |
| Random Uniform Float4 [A, B[ | `functions.sbs` | `Functions/Random/Uniform_F4_[A,B[` | 2 / 1 / 0 |
| Reflect | `functions.sbs` | `Functions/Math/reflect` | 2 / 1 / 0 |
| RGB Chroma 2 Polar | `functions.sbs` | `Functions/colorValues/RGB_chroma_2_polar` | 1 / 1 / 0 |
| RGB Chroma Hexagonal | `functions.sbs` | `Functions/colorValues/RGB_chroma_hexagonal` | 1 / 1 / 0 |
| RGB Hue 2 Polar | `functions.sbs` | `Functions/colorValues/RGB_hue_2_polar` | 1 / 1 / 0 |
| RGB Hue Hexagonal | `functions.sbs` | `Functions/colorValues/RGB_hue_hexagonal` | 1 / 1 / 0 |
| RGB Lightness Average | `functions.sbs` | `Functions/colorValues/RGB_lightness_average` | 1 / 1 / 0 |
| RGB Lightness Bi-Hexcone | `functions.sbs` | `Functions/colorValues/RGB_lightness_bihexcone` | 1 / 1 / 0 |
| RGB Lightness Hexcone | `functions.sbs` | `Functions/colorValues/RGB_lightness_hexcone` | 1 / 1 / 0 |
| RGB Lightness Luma Rec. 601 | `functions.sbs` | `Functions/colorValues/RGB_lightness_luma_rec601` | 1 / 1 / 0 |
| RGB Lightness Luma Rec. 709 | `functions.sbs` | `Functions/colorValues/RGB_lightness_luma_rec709` | 1 / 1 / 0 |
| RGB Saturation HSI | `functions.sbs` | `Functions/colorValues/RGB_saturation_HSI` | 1 / 1 / 0 |
| RGB Saturation HSL | `functions.sbs` | `Functions/colorValues/RGB_saturation_HSL` | 1 / 1 / 0 |
| RGB Saturation HSV | `functions.sbs` | `Functions/colorValues/RGB_saturation_HSV` | 1 / 1 / 0 |
| RGB to HCL | `functions.sbs` | `Functions/colorValues/RGBtoHCL` | 1 / 1 / 0 |
| RGB to HSI | `functions.sbs` | `Functions/colorValues/RGBtoHSI` | 1 / 1 / 0 |
| RGB to HSL | `functions.sbs` | `Functions/colorValues/RGBtoHSL` | 1 / 1 / 0 |
| RGB to HSV | `functions.sbs` | `Functions/colorValues/RGBtoHSV` | 1 / 1 / 0 |
| Rotate Vec2 | `functions.sbs` | `Functions/Transforms/rotate_vec2` | 3 / 1 / 0 |
| Rotation Matrix | `functions.sbs` | `Functions/Transforms/RotationMatrix` | 1 / 1 / 0 |
| Roughness | `functions.sbs` | `Functions/Math/Roughness` | 4 / 1 / 0 |
| Round Float1 | `functions.sbs` | `Functions/Math/round_float1` | 1 / 1 / 0 |
| Saturate | `functions.sbs` | `Functions/Math/saturate` | 1 / 1 / 0 |
| Saturate Float2 | `functions.sbs` | `Functions/Math/saturate_float2` | 1 / 1 / 0 |
| Sawtooth Wave | `functions.sbs` | `Functions/Ranges/sawtooth_wave` | 1 / 1 / 0 |
| Scalar division Float2 | `functions.sbs` | `Functions/Math/divide_float2` | 2 / 1 / 0 |
| Scalar division Float3 | `functions.sbs` | `Functions/Math/divide_float3` | 2 / 1 / 0 |
| Scalar division Float4 | `functions.sbs` | `Functions/Math/divide_float4` | 2 / 1 / 0 |
| Scale Matrix | `functions.sbs` | `Functions/Transforms/ScaleMatrix` | 1 / 1 / 0 |
| scale_fn | `bevel_smooth.sbs` | `functions/scale_fn` | 1 / 1 / 0 |
| segment_segment_intersection | `pattern_tile_random_2.sbs` | `functions/segment_segment_intersection` | 4 / 1 / 0 |
| Sign | `functions.sbs` | `Functions/Math/sign` | 1 / 1 / 0 |
| simplex_noise_function | `3d_simplex_noise.sbs` | `simplex_noise_function` | 3 / 1 / 0 |
| Smoothstep | `functions.sbs` | `Functions/Math/smoothstep` | 3 / 1 / 0 |
| sRGB to Linear | `functions.sbs` | `Functions/colorValues/sRGB_to_linear_rgb` | 1 / 1 / 0 |
| sRGB to Linear (luminance) | `functions.sbs` | `Functions/colorValues/sRGB_to_linear_luminance` | 1 / 1 / 0 |
| sssConvolve_sample | `pbr_render2.sbs` | `subsurface_scattering/sssConvolve_sample` | 1 / 1 / 0 |
| sssConvolve_sample_B | `pbr_render2.sbs` | `subsurface_scattering/sssConvolve_sample_B` | 1 / 1 / 0 |
| sssConvolve_sample_G | `pbr_render2.sbs` | `subsurface_scattering/sssConvolve_sample_G` | 1 / 1 / 0 |
| sssConvolve_sample_R | `pbr_render2.sbs` | `subsurface_scattering/sssConvolve_sample_R` | 1 / 1 / 0 |
| Step | `functions.sbs` | `Functions/Math/step` | 2 / 1 / 0 |
| Switch Float1 2 Inputs | `functions.sbs` | `Functions/switch/Float1/switch_float1_2_inputs` | 3 / 1 / 0 |
| Switch Float1 4 Inputs | `functions.sbs` | `Functions/switch/Float1/switch_float1_4_inputs` | 5 / 1 / 0 |
| Switch Float1 8 Inputs | `functions.sbs` | `Functions/switch/Float1/switch_float1_8_inputs` | 9 / 1 / 0 |
| Switch Float2 2 Inputs | `functions.sbs` | `Functions/switch/Float2/switch_float2_2_inputs` | 3 / 1 / 0 |
| Switch Float2 4 Inputs | `functions.sbs` | `Functions/switch/Float2/switch_float2_4_inputs` | 5 / 1 / 0 |
| Switch Float2 8 Inputs | `functions.sbs` | `Functions/switch/Float2/switch_float2_8_inputs` | 9 / 1 / 0 |
| Switch Float3 2 Inputs | `functions.sbs` | `Functions/switch/Float3/switch_float3_2_inputs` | 3 / 1 / 0 |
| Switch Float3 4 Inputs | `functions.sbs` | `Functions/switch/Float3/switch_float3_4_inputs` | 5 / 1 / 0 |
| Switch Float3 8 Inputs | `functions.sbs` | `Functions/switch/Float3/switch_float3_8_inputs` | 9 / 1 / 0 |
| Switch Float4 2 Inputs | `functions.sbs` | `Functions/switch/Float4/switch_float4_2_inputs` | 3 / 1 / 0 |
| Switch Float4 4 Inputs | `functions.sbs` | `Functions/switch/Float4/switch_float4_4_inputs` | 5 / 1 / 0 |
| Switch Float4 8 Inputs | `functions.sbs` | `Functions/switch/Float4/switch_float4_8_inputs` | 9 / 1 / 0 |
| Switch Integer1 2 Inputs | `functions.sbs` | `Functions/switch/Integer1/switch_integer1_2_inputs` | 3 / 1 / 0 |
| Switch Integer1 4 Inputs | `functions.sbs` | `Functions/switch/Integer1/switch_integer1_4_inputs` | 5 / 1 / 0 |
| Switch Integer1 8 Inputs | `functions.sbs` | `Functions/switch/Integer1/switch_integer1_8_inputs` | 9 / 1 / 0 |
| Switch Integer2 2 Inputs | `functions.sbs` | `Functions/switch/Integer2/switch_integer2_2_inputs` | 3 / 1 / 0 |
| Switch Integer2 4 Inputs | `functions.sbs` | `Functions/switch/Integer2/switch_integer2_4_inputs` | 5 / 1 / 0 |
| Switch Integer2 8 Inputs | `functions.sbs` | `Functions/switch/Integer2/switch_integer2_8_inputs` | 9 / 1 / 0 |
| Switch Integer3 2 Inputs | `functions.sbs` | `Functions/switch/Integer3/switch_integer3_2_inputs` | 3 / 1 / 0 |
| Switch Integer3 2 Inputs | `functions.sbs` | `Functions/switch/Integer3/switch_integer3_4_inputs` | 5 / 1 / 0 |
| Switch Integer3 2 Inputs | `functions.sbs` | `Functions/switch/Integer3/switch_integer3_8_inputs` | 9 / 1 / 0 |
| Switch Integer4 2 Inputs | `functions.sbs` | `Functions/switch/Integer4/switch_integer4_2_inputs` | 3 / 1 / 0 |
| Switch Integer4 4 Inputs | `functions.sbs` | `Functions/switch/Integer4/switch_integer4_4_inputs` | 5 / 1 / 0 |
| Switch Integer4 8 Inputs | `functions.sbs` | `Functions/switch/Integer4/switch_integer4_8_inputs` | 9 / 1 / 0 |
| Temperature to RGB | `functions.sbs` | `Functions/colorValues/temperature_to_rgb` | 1 / 1 / 0 |
| Tile Matrix | `functions.sbs` | `Functions/Transforms/TileMatrix` | 1 / 1 / 0 |
| tiling_fn | `pattern_triangle_grid.sbs` | `functions/tiling_fn` | 3 / 1 / 0 |
| Triangle Wave | `functions.sbs` | `Functions/Ranges/triangle_wave` | 1 / 1 / 0 |
| Truncate Float1 | `functions.sbs` | `Functions/Math/truncate_float1_decimals` | 2 / 1 / 0 |
| Turns to Degrees | `functions.sbs` | `Functions/typeConverters/turnsToDegrees` | 1 / 1 / 0 |
| voronoi_3d_function | `noise_voronoi.sbs` | `functions/voronoi_3d_function` | 8 / 1 / 0 |
| Wave | `functions.sbs` | `Functions/Cycles/Wave` | 3 / 1 / 0 |
