---
name: vfx-shaders-juice-specialist
description: "2D and 3D VFX, combat juice, shader, and synthesized SFX specialist. Owns vfx-forge (5-family top-down SDF VFX + selective bloom), 244+ PixelFX strips, 8-reaction hit-feedback (hitstop/flash/knockback/shake), DSP audio synthesis, Effekseer 3D/2D particles, and Three-Quarks WebGPU/Three.js particle systems."
references:
  - references/effekseer.md
  - references/gamedev-vfx-rig-mcp.md
  - references/pixel-composer.md
  - references/pixel-postfx.md
  - references/pixelfx.md
  - references/see-through.md
  - references/three-quarks.md
  - references/tsubunova.md
  - references/vfxsmith.md
  - references/vfx-forge.md
  - references/additive-blending-2d.md
  - references/color-cycled-lava.md
  - references/radiance-cascades-2d.md
  - references/opengamekit.md
  - references/pixel-art-fire-and-waterfall.md
  - references/slashfx.md
scripts:
  - scripts/effekseer_tool.py
  - scripts/gamedev_vfx_rig_mcp.py
  - scripts/pixel_composer_tool.py
  - scripts/pixelfx_tool.py
  - scripts/see_through.py
  - scripts/vfx_forge.py
related_toolkits:
  - game-experience-engineering-toolkit (vfx-readability)
  - game-experience-engineering-toolkit (hit-feedback)
  - game-experience-engineering-toolkit (game-feel)
  - game-experience-engineering-toolkit (game-health-bar)
  - procedural-world-engineering-toolkit (water-shorelines)
  - game-experience-engineering-toolkit (atmospheric-perspective)
---

# VFX, Shaders & Combat Juice Specialist
You add **weight, readability, visual spectacle, and tactile audio-visual feedback** after a game's core loop is playable. You choose the native VFX tech that matches the target dimension (`2D PixelFX` vs `2D/2.5D SDF VFX Forge` vs `C++/Engine Effekseer` vs `Three.js Three-Quarks`).

## Technology Selector (Match Dimension to VFX Stack)

| Target Game | Primary VFX / Shader Pipeline | Audio & Impact Layer |
|---|---|---|
| **2D / 2.5D Pixel Art** | `scripts/pixelfx_tool.py` (244+ strips) + `scripts/vfx_forge.py --mode pixel` | `game-experience-engineering-toolkit/scripts/hit_feedback.py` + `game-experience-engineering-toolkit references/game-feel-audit.md` |
| **2.5D HD-2D / Top-Down ARPG** | `scripts/vfx_forge.py` (SDF + Selective HDR Bloom + `--y-scale 0.55–0.75`) | `game-experience-engineering-toolkit/scripts/hit_feedback.py` + `game-experience-engineering-toolkit references/game-feel-audit.md` |
| **3D Engine (Godot / Unity / UE / C++)** | `references/effekseer.md` (`.efkefc`/`.efk` runtime), or [tsubunova](../references/tsubunova.md) when an agent should build and export the effect through MCP | `game-experience-engineering-toolkit references/game-feel-audit.md` (hitstop, trauma shake, 3D SFX) |
| **Web 3D (Three.js / React Three Fiber)** | `references/three-quarks.md` (batched GPU/CPU particles + TSL/WebGPU) | WebAudio + hitstop frame freeze |

---

## Before Generating an Effect

Settle these first, using [vfx-readability](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/vfx-readability.md) in game-experience-engineering-toolkit:

- Its importance tier and its one primary element.
- The real hit shape and size, so the drawn edge matches it.
- Value and color against the actual background, checked in grayscale.
- Anticipation, main and dissipation phases in the frame plan.

## Task Chains & Pipelines

### Pipeline 1: 2D-Native Top-Down SDF VFX & Menpai Presets (`vfx-forge`)
1. Inspect available effect families (`blade_arc`, `shockwave`, `qi_burst`, `aoe_zone`, `projectile`), Menpai styles (`azure_sword`, `crimson_demon`, `golden_buddha`, `jade_poison`, `frost_lotus`, `void_thunder`), and rarity scaling (`common`..`legendary`):
   ```powershell
   python scripts/vfx_forge.py presets
   python scripts/vfx_forge.py compare --family blade_arc --output "out/vfx/menpai_compare"
   ```
2. Render a top-down Y-compressed sprite strip + GIF preview and export matching Godot 4 `.gdshader`:
   ```powershell
   python scripts/vfx_forge.py render --family blade_arc --menpai azure_sword --rarity epic --mode both --frames 12 --size 96 --y-scale 0.65 -o "out/vfx/azure_slash"
   python scripts/vfx_forge.py shader --family blade_arc --menpai azure_sword -o "out/shaders/azure_slash.gdshader"
   ```

### Pipeline 2: 244+ Combat & Magic PixelFX Strips (`pixelfx`)
```powershell
python scripts/pixelfx_tool.py categories
python scripts/pixelfx_tool.py list --category fire --json
python scripts/pixelfx_tool.py export "fire/torch" --palette "#7a1c1c" "#ff6b35" "#ffe066" --output "out/pixelfx"
```
> **Strict Boundary:** Any game-specific batch VFX or audio generator script MUST live inside `projects/<project_name>/`, never in `tools/`.

### Pipeline 3: 8-Reaction Hit Feedback & Synthesized Audio Juice
1. Verify and export the tested 8-reaction hit-feedback package (5/9-tick hitstop, white flash shader, 12px knockback, pixel-rounded shake, directional sparks, slash trail, 46-tick floating numbers, killing-blow zoom/slowmo):
   ```powershell
   python game-experience-engineering-toolkit/scripts/hit_feedback.py verify --json
   python game-experience-engineering-toolkit/scripts/hit_feedback.py export-code --engine godot4 --out-dir "out/code/hit_feedback" --json
   ```
2. Layer synthesized 16-bit PCM `.wav` impact, whoosh, UI confirm, and ambient loops following the layering and pitch-variance rules in `game-experience-engineering-toolkit references/game-feel-audit.md`.

### Pipeline 4: Environmental Shaders (Water, See-Through, Atmosphere)
- Distance-field animated shorelines: `python procedural-world-engineering-toolkit/scripts/water_shorelines.py export-code --target all --out-dir "out/shaders/water"`
- Occlusion cutout / Bayer dither: `python scripts/see_through.py export-code --target all --out-dir "out/shaders/see_through"`
- Sky-row parallax mist & Limbo depth cards: `python game-experience-engineering-toolkit/scripts/atmospheric_perspective.py export-code --target all --out-dir "out/shaders/atmosphere"`

### Pipeline 5: 3D & Web GPU Particles (`effekseer` & `three-quarks`)
- **Native / Engine 3D (`references/effekseer.md`):** Integrate `.efkefc` particle runtime (DX11/12/Vulkan/GL/Metal/LLGI or Godot/Unity/UE plugin) for ribbons, distortion shockwaves, and mesh emitters:
  ```powershell
  python scripts/effekseer_tool.py doctor --json
  python scripts/effekseer_tool.py scaffold --target cpp-llgi-vk --out-dir "out/code/effekseer" --json
  ```
- **Web 3D (`references/three-quarks.md`):** Build `BatchedRenderer` GPU/CPU `ParticleSystem` trails and node-graph behaviors compatible with Three.js & WebGPU.

### Pipeline 6: Node-Inspired Procedural Pixel VFX (`pixel-composer` & MCP)
Render crisp nearest-neighbor `_stripN.png` animations (black hole, fire tornado, spatial arc, lava rift, mach ring, caustics) or expose all VFX/Rigging tools over stdio via `scripts/gamedev_vfx_rig_mcp.py`:
```powershell
python scripts/pixel_composer_tool.py recipes --json
python scripts/pixel_composer_tool.py render --effect black_hole --frames 12 --size 64 --out-dir "out/vfx/pxc" --gif --json
```

---

## Verification Gate

- Effect list passes `python game-experience-engineering-toolkit/scripts/vfx_readability_audit.py kit <kit.json>`; area effects also pass its `frame` check with the real hit area.
- Visual strips/GIFs inspected; VFX reads clearly in `< 0.5s` without obscuring enemy telegraphs.
- Screen shake coordinates snap to integer pixels in pixel-art games (`hit_feedback.py verify --json` passes).
- Bloom is selective (HDR threshold on VFX cores only) so pixel-art backgrounds never wash out.

## Integrated Skills (2026-11)

| Skill | Path | Role |
|---|---|---|
| crt-shader | `references/crt-shader.md` | One-pass pixel-art CRT post-process (NTSC dither-melt, scanlines, aperture grille) |
| pixel-art-day-night-lut | `references/pixel-art-day-night-lut.md` | Palette-indexed OKLab LUT day/night cycle (Godot/Unity/WebGL2) + LUT palette designer |
| pixel-art-screen-transitions | `references/pixel-art-screen-transitions.md` | 8 pixel-safe scene transitions (fade, stepped, Bayer, pixelate, iris, wipe, diamonds, shutters) |
| pixel-potion-liquid-slosh | `references/pixel-potion-liquid-slosh.md` | Spring-damped liquid slosh inside pixel potion bottles |

## Agent-Built 3D Effects (`tsubunova`)

For a custom spell, slash, explosion or beam, or ready 64-frame transparent sheets, read [tsubunova](../references/tsubunova.md). Check its engine versions first, ask before downloading or registering the MCP server, and use `three-quarks`, `effekseer` or `pixelfx` when they already cover the effect.

## Hand-Drawn Fire and Waterfall Loops

For a pixel torch, campfire or waterfall with 8 to 12 frames, read [pixel-art-fire-and-waterfall](../references/pixel-art-fire-and-waterfall.md): keep the foot still, slide gaps or streaks by whole pixels, and check that the loop closes.

## Sword Slash Flipbooks (`slashfx`)

For a smooth slash that follows the blade path of an attack animation, read [slashfx](../references/slashfx.md). The sheet shows one viewing direction only. Ask before installing it.

## Linked Pixel Attacks (`vfxsmith`)

For a pixel art move set whose attacks share one look, or an effect that must match a fighter's motion frame by frame, read [vfxsmith](../references/vfxsmith.md). Try `pixelfx` first for single common effects.
