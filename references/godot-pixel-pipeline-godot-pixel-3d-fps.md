> Part of the [godot-pixel-pipeline](godot-pixel-pipeline.md) module. Its scripts are in `scripts/`; engine templates, presets and prompts are the `tools/godot-pixel-pipeline-*` files.
# Godot Pixel 3D & 2.5D FPS

Configure retro low-poly 3D environments and Doom/Wolfenstein-style 2.5D FPS pipelines in Godot 4.x.

## When to Use

- Styling `StandardMaterial3D` for PS1/retro low-poly pixel textures.
- Importing `.glb` models from Blender and permanently extracting materials and textures.
- Building a 2.5D FPS with 3D walls (`GridMap` or meshes), `Sprite3D` billboard enemies, and a `CanvasLayer` HUD weapon.
- Implementing authentic 90s low-resolution 3D rendering via `SubViewportContainer` (`stretch_shrink`).

## Steps

### Retro StandardMaterial3D Settings

Apply these values on every 3D pixel material (or batch-apply with `tools/godot-pixel-pipeline-apply_retro_3d_preset.gd`):

- `Texture Filter = Nearest` (enum 0; never leave default `Linear With Mipmaps`, enum 3).
- `Shading > Mode = Per-vertex` (retro faceted lighting).
- `Metallic = 0.0`, `Roughness = 1.0`, `Specular = 0.0` (removes modern glossy highlights).
- `Transparency = Disabled` (opaque) or `Alpha Scissor` with threshold `0.5` (sharp cutout alpha).
- Enable `Vertex Color > Use as Albedo` if using Blender vertex colors.

### Retro Environment & Lighting

- Set `WorldEnvironment -> Tonemap -> Mode = Linear` (filmic tonemappers shift palette colors).
- Set `Ambient Light -> Source = Color` with a flat fill color.
- Disable `Glow`, `SSAO`, `SSIL`, and `SDFGI`.

### Blender glTF (.glb) Import Workflow

1. Select the `.glb` in FileSystem -> Import dock -> **Advanced** -> **Actions... -> Extract Materials** into `res://assets/materials/`.
2. Run **Extract Textures** into `res://assets/sprites/` and apply Lossless / Mipmaps Off / Detect 3D Off import settings.
3. Run `tools/godot-pixel-pipeline-set_nearest_materials.gd` via `File > Run` (`Ctrl+Shift+X`) in the Godot editor to permanently set `TEXTURE_FILTER_NEAREST` across all `.tres`/`.material` files. For quick game jams, attach `tools/godot-pixel-pipeline-auto_nearest.gd` to the scene root instead.

### FPS Architecture (2.5D)

- **Walls/Floors**: Use `GridMap` + `MeshLibrary` or modular meshes with 64x64 or 128x128 pixel PNGs and `UV1 > Scale` tiling (`meters/texel = mesh_size_m / tex_px`).
- **Enemies/Props (`Sprite3D`)**: Set `Texture Filter = Nearest`, `Billboard = Enabled`, `Pixel Size = 1.0 / PPU`, `Alpha Cut = Discard` (writes depth buffer; avoid `Disabled`), `Shaded = Off` (classic Doom) or `On`, `Centered = Off`, `Offset = Vector2(-w/2, -h)`.
- **HUD Weapon**: Place a `CanvasLayer` after `SubViewportContainer`, add a `Sprite2D`, and attach `tools/godot-pixel-pipeline-weapon_sprite.gd` with an integer `scale_factor`.

### Low-Resolution Render (SubViewportContainer)

1. Add `SubViewportContainer` (`Anchor Preset = Full Rect`, `Stretch = On`, `Stretch Shrink = 6` for 320x180 on 1080p or `3` for 640x360, `Texture Filter = Nearest`).
2. Add a child `SubViewport` (`MSAA 3D = Disabled`, `Screen Space AA = Disabled`) and move the entire 3D world inside it.
3. Keep `HUD (CanvasLayer)` as a sibling after `SubViewportContainer` so UI and weapons stay crisp.
4. If using `psx_retro.gdshader`, set `vertex_snap_res` equal to the SubViewport vertical resolution (e.g. `180.0` or `240.0`).

## Gotchas

- Forgetting `Texture Filter = Nearest` on `SubViewportContainer` makes the entire low-res render blurry.
- Leaving `Alpha Cut = Disabled` on `Sprite3D` disables depth writes and causes overlapping enemies to sort incorrectly.
- Use `scripts/godot_pixel_ppu_texel_calc.py` to keep `pixel_size`, wall texel density, and `stretch_shrink` mathematically consistent.
