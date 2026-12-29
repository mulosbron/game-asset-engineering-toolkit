---
name: pixel-cleanup-normals-pipeline
description: "Specialist for 2D pixel asset post-processing and engine readiness: U2-Net background removal, AI grid snapping, Lospec palette quantization/dithering, 2D tangent-space normal maps (_n.png), uniform strip slicing, 9-slice loot window UI, and Godot/GameMaker/Unity pixel-perfect imports."
references:
  - references/backgroundremover.md
  - references/godot-pixel-pipeline.md
  - references/image-to-pixel.md
  - references/loot-window.md
  - references/pixel-perfect.md
  - references/pixel-purifier.md
  - references/pixel-snapper.md
  - references/pixelorama.md
  - references/spritefusion-pixel-snapper.md
  - references/spritefusion-sprite-normals.md
scripts:
  - scripts/godot_pixel_tool.py
  - scripts/image_to_pixel.py
  - scripts/loot_window.py
  - scripts/normal_map_gen.py
  - scripts/pixel_perfect.py
  - scripts/pixel_snapper.py
  - scripts/sprite_slicer.py
---

# Pixel Cleanup, Normals & Engine Import Specialist
You turn raw, messy, high-res, or unlit 2D sprites into **crisp integer-grid pixel art** with locked palettes, tangent-space 2D normal maps (`_n.png`), uniform `_stripN.png` animations, and lossless `Nearest` engine imports.

## Owned Skills & CLI Tools

| Step | Skill Doc | CLI Tool / Library | Purpose |
|---|---|---|---|
| **1. Matte Removal** | `references/backgroundremover.md` | `libraries/com.github.nadermx.backgroundremover` | Clean U2-Net alpha cutout |
| **2. Grid Snap (Python)** | `references/pixel-snapper.md` | `scripts/pixel_snapper.py` | Snap blurry AI pixel art to integer grid + `pico8`/`db16`/`gameboy` |
| **3. Grid Snap (Rust/WASM)** | `references/spritefusion-pixel-snapper.md` | `libraries/com.github.hugo-dz.spritefusion-pixel-snapper` | High-speed Rust/WASM snapping + custom hex palette quantization |
| **Grid Snap (Aseprite, optional)** | `references/pixel-purifier.md` | [Pixel Purifier](https://exope-art.itch.io/pixel-purifier) extension | Live preview and manual grid when the scripts fall short. Install only after the user agrees |
| **4. Dither & Art Direction** | `references/image-to-pixel.md` | `scripts/image_to_pixel.py` | 16 dithers, Lospec palettes, outer/inner outlines, tilesets |
| **5. 2D Normal Maps** | `references/spritefusion-sprite-normals.md` | `scripts/normal_map_gen.py` + `libraries/com.github.hugo-dz.spritefusion-sprite-normals` | Faceted / outline-bevel / boxy / floor-tile `_n.png` + `_m.png` |
| **6. Sheet Slicing & Editor** | `references/pixelorama.md` | `scripts/sprite_slicer.py` | Slice grids into Bottom-Center `_stripN.png` |
| **7. Pixel UI Frames** | `references/loot-window.md` | `scripts/loot_window.py` | 9-slice (`96x96`, `16px` cut) loot window & rarity UI export |
| **8. Engine Imports & QA** | `references/pixel-perfect.md`, `references/godot-pixel-pipeline.md` | `scripts/pixel_perfect.py`, `scripts/godot_pixel_tool.py` | 8 pixel-perfect rules + Godot lossless `.import` + integrity check |

---

## Task Chains & Pipelines

### Pipeline 1: Raw / AI Sprite -> Clean Integer-Grid & Locked Palette
1. Strip solid/noisy backgrounds cleanly using `references/backgroundremover.md` before quantizing.
2. Snap jittered logical pixels back to a uniform grid:
   ```powershell
   # Fast Python grid snap + palette lock (pico8, db16, gameboy, or --custom-hex)
   python scripts/pixel_snapper.py "raw/ai_potion.png" --palette db16 --native -o "out/clean/potion_1x.png"
   ```
   If the grid is uneven or the result is still poor, offer the Aseprite route in [pixel-purifier](../references/pixel-purifier.md): it covers the check, the install and the use.
3. Or convert high-res concept art with art-direction profiles (`clean-sprite`, `jrpg-16bit`, `dark-fantasy`, `pico-8`, `retro-handheld`, `1bit-noir`, `egregore-clay`, `farming-25d`):
   ```powershell
   python scripts/image_to_pixel.py list
   python scripts/image_to_pixel.py convert "raw/hero_concept.png" --profile jrpg-16bit --width 48 --dither bayer4 --outline outer --normal-map --out-dir "out/clean"
   ```

### Pipeline 2: 2D Tangent Normal, De-Lit Albedo & Cavity Mask Generation (`_n.png`)
Always generate normals **after** snapping/outlining (and after `flat2iso` if isometric):
```powershell
# Character / Organic Sprite (@xprite/lighter Lab-clustered faceted normals + auto painted-light + de-lit albedo + lighting GIF preview)
python scripts/normal_map_gen.py "out/clean/hero_1x.png" --mode faceted --preset character --delight --steps 6 --mask --preview -o "out/clean/hero_1x_n.png" --json

# Isometric / Rectangular Crate or Wall (1.5px boxy bevel, or --mode faceted --preset architecture for brick walls)
python scripts/normal_map_gen.py "out/flat2iso/crate.png" --mode boxy --bevel 1.5 -o "out/flat2iso/crate_n.png" --json

# Top-Down / Iso Floor Tile (3x3 mortar gap relief)
python scripts/normal_map_gen.py "out/tiles/cobble.png" --mode floor-tile -o "out/tiles/cobble_n.png" --json
```
Export Godot 4 stepped `canvas_item` light shader snippet anytime via `--export-shader godot4`.

### Pipeline 3: Uniform Strip Slicing & Loot Window 9-Slice UI
```powershell
python scripts/sprite_slicer.py "out/clean/enemy_grid.png" --width 32 --height 32 --gamemaker-strip --output "out/strips" --prefix "goblin"
python scripts/loot_window.py demo --scale 4 --out "out/ui/loot_demo.png"
```

### Pipeline 4: Engine Pixel-Perfect Import & 10-Point Integrity Audit
```powershell
# Godot 4: lossless import (compress/mode=0, mipmaps=false, detect_3d=0) + 10-point check
python scripts/godot_pixel_tool.py batch-process --src "out/clean" --dst "projects/<game>/assets/sprites" --scale 1 --alpha 128 --create-imports
python scripts/godot_pixel_tool.py batch-import "projects/<game>/assets/sprites"
python scripts/godot_pixel_tool.py check-integrity "projects/<game>"

# Cross-engine mixel & scale audit
python scripts/pixel_perfect.py inspect-assets "projects/<game>/assets/sprites" --json
python scripts/pixel_perfect.py verify --json
```

---

## Verification Gate

- `pixel_perfect.py inspect-assets` confirms consistent native pixel scale (zero mixels).
- `godot_pixel_tool.py check-integrity` reports zero VRAM-compressed textures, zero mipmaps on pixel textures, and `.gdignore` inside raw staging folders.
- All strips use uniform cells, **Bottom-Center** anchor, and matching `_n.png` dimensions.
