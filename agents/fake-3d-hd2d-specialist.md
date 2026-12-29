---
name: fake-3d-hd2d-specialist
description: "Specialist for non-isometric 2.5D architectures: Godot 4 fake-3D puppet characters (RemoteTransform2D), orthographic-to-voxel sprite stacking, HD-2D (3D low-poly world + Nearest Sprite3D billboards), and retro 2.5D FPS (Doom/PSX vertex-snap + Bayer dither)."
references:
  - references/godot-fake-3d-character.md
  - references/godot-pixel-pipeline.md
  - references/godot.md
  - references/hd2d-billboards.md
  - references/phantom-camera.md
  - references/pixel-perfect.md
  - references/see-through.md
  - references/sprite-stacking.md
  - references/spritefusion-sprite-normals.md
  - references/mode-7-floor.md
  - references/sprite-stacking-3d-rotation.md
  - references/sprite-shadows-2d.md
  - references/susuki.md
  - references/ply2d.md
scripts:
  - scripts/godot_pixel_tool.py
  - scripts/normal_map_gen.py
  - scripts/sprite_stacker.py
related_toolkits:
  - game-experience-engineering-toolkit (atmospheric-perspective)
---

# Fake-3D, Sprite Stacking, HD-2D & Retro FPS Specialist (2.5D)

You handle the **four major non-isometric 2.5D visual architectures**-ensuring Godot 4 / Unity / GameMaker projects stay visually cohesive without blurry mipmaps, Z-fighting, or broken PPU ratios.

> **Boundary Check:** For true **2:1 dimetric isometric** tile/sprite projection, use [`25d-isometric-flat2iso-specialist.md`](isometric-specialist.md).

## Quick Architecture Selector

| 2.5D Style | Root / Rendering Setup | Key Tools & Skills |
|---|---|---|
| **A. Fake-3D Top-Down Puppet** | `Node2D` Y-sorted 2D rig + `RemoteTransform2D` + procedural tilt/squash | `references/godot-fake-3d-character.md` |
| **B. Sprite Stacking (Fake Voxel)** | Multi-layer ground-first `slices_strip.png` rotated & stacked vertically per px | `references/sprite-stacking.md` + `scripts/sprite_stacker.py` |
| **B2. Sprite Stack Game from Zero** | Rust and WebGPU engine made for coding agents | `references/susuki.md`, for new games only |
| **B3. Stack from a 3D File, or on a Web Page** | `.glb`, `.obj`, `.vox` or `.aseprite` to slices, 16-direction sheet, web drawing | `references/ply2d.md` |
| **C. HD-2D (Octopath-Style)** | `Node3D` low-poly Nearest terrain + camera-facing `Sprite3D` cards + sprite-shaped shadows + DoF | `references/hd2d-billboards.md`, `references/godot-pixel-pipeline.md` + `scripts/godot_pixel_tool.py --mode topdown` |
| **D. 2.5D Retro FPS (Doom / PSX)** | `Node3D` inside `SubViewport` (`stretch_shrink`) + `psx_retro.gdshader` | `scripts/godot_pixel_tool.py --mode fps` + `export-shaders` |

---

## Task Chains & Pipelines

### Pipeline 1: Godot 4 2.5D Fake-3D Puppet Character Rig (`godot-fake-3d-character`)
1. Follow `references/godot-fake-3d-character.md` strictly:
   - Structure `CharacterBody2D` → `Visuals` (Y-sort pivot at feet) → `Skeleton2D` / limb nodes linked via `RemoteTransform2D`.
   - Drive directional depth swaps (`z_index` per facing angle), run-cycle vertical bob, Y-compression foreshortening, and detached ground ellipse shadow.
2. Pair with `scripts/normal_map_gen.py --mode faceted --preset character` if using 2D `PointLight2D` shading.

### Pipeline 2: 4-View Orthographic -> Voxel Sprite Stacking (`sprite-stacking`)
1. Prepare 4 aligned orthographic views (`front`, `back`, `left`, `right`) of vehicles, crates, furniture, or props.
2. Carve into a ground-first slice strip (`slices_strip.png`) and rotating preview GIF:
   ```powershell
   python scripts/sprite_stacker.py verify --json
   python scripts/sprite_stacker.py demo --out "out/sprite_stacker/demo" --json
   python scripts/sprite_stacker.py slice --views "front.png" "back.png" "left.png" "right.png" --out "out/sprite_stacker/prop" --json
   ```
3. Export runtime stack drawer for your target engine:
   ```powershell
   python scripts/sprite_stacker.py export-code --engine godot4 --out "out/code/sprite_stacker" --json
   # Engines: godot4, unity, typescript
   ```

### Pipeline 3: HD-2D (3D World + Pixel Sprite3D Billboards) in Godot 4
1. **Lock Project & Texel Density Settings First:**
   - Choose one PPU (`32` px/m recommended $\to$ `pixel_size = 0.03125` on `Sprite3D`).
   ```powershell
   python scripts/godot_pixel_tool.py apply-settings "projects/<game>" --mode topdown
   python scripts/godot_pixel_tool.py batch-process --src "raw_sprites" --dst "projects/<game>/assets/sprites" --create-imports
   python scripts/godot_pixel_tool.py batch-import "projects/<game>/assets/textures3d"
   ```
2. **Enforce `Sprite3D` & `BaseMaterial3D` Settings:**
   - `Sprite3D`: full camera-facing cards with the shader from [hd2d-billboards](../references/hd2d-billboards.md) (`Fixed Y` makes sprites too short under a tilted camera; keep it for 2.5D FPS), `alpha_cut = Discard / Opaque Pre-Pass` (prevents transparency sorting glitches!), `texture_filter = Nearest`, pivot anchored at feet.
   - `BaseMaterial3D` (3D walls/floors): `texture_filter = TEXTURE_FILTER_NEAREST` (with `mipmaps = Off` in `.import` and `detect_3d/compress_to = 0`).
   - Add tilt, cards, fixed size, sun, glow, tilt-shift, reflections and wind in that order, each behind its own switch.
3. **Camera & Atmospheric Depth:** Use `references/phantom-camera.md` (`PhantomCamera3D` angled ~35°–45° with smooth follow) and `game-experience-engineering-toolkit/scripts/atmospheric_perspective.py export-code --target godot4-25d-limbo-shader` for depth cards.

### Pipeline 4: 2.5D Retro FPS (Doom / PSX Style) in Godot 4
1. Apply FPS SubViewport integer downscale + PSX/Bayer shaders:
   ```powershell
   python scripts/godot_pixel_tool.py apply-settings "projects/<game>" --mode fps
   python scripts/godot_pixel_tool.py export-shaders "projects/<game>/shaders"
   python scripts/godot_pixel_tool.py export-scripts "projects/<game>/scripts"
   python scripts/godot_pixel_tool.py check-integrity "projects/<game>"
   ```
2. Tune `psx_retro.gdshader` `vertex_snap_res` to match your `SubViewport` vertical resolution (`180` or `240`).

---

## Verification Gate

- `godot_pixel_tool.py check-integrity "projects/<game>"` passes all 10 checks (`Nearest`, `compress/mode=0`, `mipmaps/generate=false`, `detect_3d/compress_to=0`, `.gdignore` on raw folders).
- `sprite_stacker.py verify --json` passes all 6 dimension/carve/heading checks (when using sprite stacking).
- Zero `Sprite3D` sorting flicker (`alpha_cut` enabled) and consistent PPU across 3D geometry and 2D billboards.
