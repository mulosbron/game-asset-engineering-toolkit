> Part of the [godot-pixel-pipeline](godot-pixel-pipeline.md) module. Its scripts are in `scripts/`; engine templates, presets and prompts are the `tools/godot-pixel-pipeline-*` files.
# Godot Pixel Pipeline

Automate repeatable pixel-art asset conversion, palette locking, sprite sheet export, and Godot import patching.

## When to Use

- Batch-resizing sprites with Nearest Neighbor, cleaning semi-transparent alpha edges, or quantizing to a fixed palette PNG.
- Automating Aseprite sprite sheet exports from `.aseprite` source files via CLI.
- Exporting low-poly pixel-textured models from Blender to Godot as `.glb`.
- Batch-patching Godot `.import` files without manually clicking through every folder.
- Deciding when to pack textures into an atlas versus keeping separate files.

## Steps

1. Keep source files (`.aseprite`, `.blend`, `.psd`) in `res://assets/raw/` with an empty `.gdignore` file.
2. Export from external tools cleanly (see `references/godot-pixel-pipeline-external-exports.md`):

   - **Aseprite**: Use `Indexed` color mode locked to the project palette, export PNG only, keep Extrude off, and run `tools/godot-pixel-pipeline-aseprite_export.sh` for repeatable CLI builds.
   - **Blender**: Export as glTF Binary (`.glb`) with UVs + Normals enabled, PNG image format, `+Y Up`, optional Vertex Colors, and consistent texel density across UV islands (1-2 px island padding).

3. Run the Pillow batch processor (`scripts/godot_pixel_pipeline.py`):

   - Nearest-only resize (`--scale` integer preferred; avoid fractional `--size` ratios).
   - Alpha threshold snap (`--alpha 128`) so semi-transparent fringes become 0 or 255.
   - Quantize with `dither=NONE` against a fixed indexed palette PNG (`--palette palette.png`) or median-cut (`--colors 32`).

4. Patch Godot `.import` files in bulk with `scripts/patch_godot_imports.py` (always preview with `--dry-run` first) to enforce `compress/mode=0`, `mipmaps/generate=false`, `detect_3d/compress_to=0`, and `process/fix_alpha_border=true`.
5. Follow the atlas strategy:

   - **TileMaps**: Single atlas PNG (TileSet Atlas Source).
   - **Character animations & small props**: Separate PNGs are fine (Godot 2D auto-batches); pack into an atlas with `AtlasTexture` only when profiling shows draw-call pressure.
   - **3D textures**: Keep separate per material unless optimizing draw calls.

## Gotchas

- Never use bilinear or bicubic resizing anywhere in the pipeline.
- If fully transparent pixels consume palette slots during quantization, flood transparent pixel RGB channels with neighboring opaque colors in Aseprite.
- Using `--trim` in Aseprite CLI changes sprite bounds; recalculate Godot `Sprite2D`/`Sprite3D` pivot offsets accordingly.
