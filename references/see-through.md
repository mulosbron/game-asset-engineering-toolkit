# See-Through Occlusion (`see-through`) (2D)

Keeps the player (or active target) visible when walking behind occluders in 2D top-down / Y-sorted games-opening **only** the object that actually covers the character, with zero wasted bounding-box triggers.

---

## Scenario Routing Matrix (A / B / C / D)

Choose the look by gameplay context and **what the visual should communicate to the player** (or ask the user if unspecified):

| Context | Mode | Visual Signal & Look |
|---|---|---|
| **A, Hiding / physically behind cover (isolated tree, foliage, pillar)** | `FADE` | **Reads as "hiding / behind something."** Lowers object opacity (`fade_to = 0.4`) so foreground depth still feels natural. Simplest 1-line look; only mode that alpha-blends colors (use `DITHERED_FADE` with `keep = 0.375` for strict pixel-art palettes). |
| **B, Inside fog, mist, smoke screen, or dense canopy zone** | `DITHER` | **Reads as "inside fog or a smoke screen."** 4×4 Bayer ordered pixel drop (`clear_radius = 18`, `soft = 16`). Particulate stipple transition with **0 new off-palette colors**. |
| **C, Cave / tunnel darkness, lantern, magic sphere, or energy/miasma zone** | `CUTOUT` | **Reads as "carving vision through darkness (caves/tunnels)."** Hard circular hole (`hole_radius = 22`, `soft = 0`). Reveals player **plus nearby enemies/loot** inside the clear pocket. |
| **D, Ability / optical-device detection behind solid walls, stealth, buildings** | `SILHOUETTE` | **Reads as "sensing a target behind a wall via ability or optical/radar gear."** Leaves the occluder completely solid and draws a clipped flat-color silhouette on top (`(118, 214, 255)` calm $\rightarrow$ **`(239, 68, 68)` alarm red** when `alert_ratio >= alert_threshold`). |

---

## Pre-Code Project Audit (Always Do This First)

Before writing code, inspect the project and confirm:
1. **Engine & Language:** Godot 4, Unity, Phaser/Web, or custom renderer.
2. **Depth Sorting & Origins:** How Y-sorting works and whether sprite origins sit at the **feet/base** (`feet.y < obj.base_y` = behind). If centered, adjust to feet or warn before applying.
3. **Individual Sprites vs Tilemap Layer:** Tiles on one `TileMapLayer` share one opacity-if trees/roofs are on a single tilemap layer, tell the user before splitting or switching to per-object sprites/shader.
4. **Existing Shaders:** A sprite holds one material. If an occluder already uses a wind or outline shader, **merge** the Bayer pixel-drop block into that shader instead of overwriting `material`.
5. **Render Scale:** Check whether sprites render at `1×` art resolution or are scaled up in the scene (`pixel_scale > 1.0`).

---

## Numbers That Matter (Tuned for `20 × 36 px` Character)

Scale radii proportionally with `char_height / 36.0`, expose all parameters as inspector/shader settings, and guarantee that `fade_to = 1.0` or `radius = 0` disables the effect cleanly:

- **Behind Depth Test:** `feet.y < object.base_y` (smaller `y` in a Y-down scene).
- **Cover Test:** `3 × 4` grid over the character box; triggers when **`>= 3` of `12` (`cover_needed = 0.25`)** points hit opaque pixels (`is_pixel_opaque` / alpha mask). *Exception:* `SILHOUETTE` uses bounding-box overlap because the clip mask handles exact pixel clipping.
- **Ease:** `0.2 s` linear `move_toward` in both directions (`12` frames at `60 fps`; `ease_time = 0` snaps immediately).
- **Fade:** `fade_to = 0.4` (`40%` opacity).
- **Dither:** `clear_radius = 18.0 px`, `soft = 16.0 px` (fully solid beyond `34 px`), 4×4 Bayer matrix per art pixel.
- **Cutout:** `hole_radius = 22.0 px`, `soft = 0.0`.
- **Silhouette:** Calm `(118, 214, 255)` (`#76D6FF`) $\rightarrow$ Stealth Alarm `(239, 68, 68)` (`#EF4444`) when `alert_ratio >= alert_threshold` (default `0.7`). Pick colors unused elsewhere in the scene.

---

## CLI Pipeline (`scripts/see_through.py`)

Always pass `--json` in agent workflows:

```powershell
# Run 10-point automated verification suite (depth, 3/12 cover, 60fps ease, Bayer/Cutout radii, stealth alarm, null check)
python scripts/see_through.py verify --json

# Render 5-panel visual comparison strip (Fade, Dither, Cutout, Silhouette Calm, Silhouette Alarm Red)
python scripts/see_through.py demo --out-dir out/see_through --upscale 2 --json

# Export Godot 4 & Unity scripts/shaders
python scripts/see_through.py export-code --target all --out-dir out/see_through/code --json
```

### Bundled References & Multi-Engine Runtime Scripts
- **Deep References (`references/`):** [`project-fit.md`](see-through-project-fit.md), [`algorithm.md`](see-through-algorithm.md), [`engines.md`](see-through-engines.md), [`pitfalls.md`](see-through-pitfalls.md), [`acceptance.md`](see-through-acceptance.md).
- **Godot 4 (`scripts/godot/`):** `see_through.gd`, `see_through_math.gd`, `see_through.gdshader`, `see_through_scaled.gdshader`, `flat_color.gdshader`, `outline.gdshader` (1 px clipped outline look).
- **Unity (`scripts/unity/`):** `SeeThroughOccluder.cs`, `SeeThroughWindow.shader`, `SeeThroughWindow.hlsl`, `SeeThroughFlat.shader`, `SeeThroughOutline.shader`.
- **Web / Canvas / Phaser (`scripts/web/`):** `see-through.mjs` (zero-dependency ESM runtime) + `see-through.test.mjs` (`node tools/see-through-see-through.test.mjs`).

### Exported CLI Templates (`scripts/see_through.py export-code`)
- `godot4-script` (`see_through.gd`): Per-object `ShaderMaterial`, `is_pixel_opaque` 3×4 cover test, `CLIP_CHILDREN_AND_DRAW` ghost sync (`animation`, `frame`, `flip_h`), and stealth `alert_ratio` alarm-red switching.
- `godot4-window-shader` (`see_through.gdshader`): Unified `DITHER` (`soft > 0`) + `CUTOUT` (`soft = 0`) with `pixel_scale` division so scaled scenes keep crisp art-pixel Bayer dots.
- `godot4-flat-shader` (`flat_color.gdshader`): Flat silhouette tint for the clipped character ghost.
- `unity-window-shader` (`SeeThroughWindow.shader`): HLSL `clip()` equivalent for Unity 2D sprites.

---

## Pitfalls & Verification Checklist

### Common Pitfalls
- **Bounding-box trigger on Fade/Dither/Cutout:** Triggers too early (~10 px outside foliage); always test feet depth + `3 × 4` opaque pixel cover first.
- **Dithering the entire sprite:** Causes flickering and visual noise; only dither a local window around `center = feet - (0, char_height * 0.5)`.
- **Scaled scenes without `pixel_scale`:** `floor(world)` shrinks Bayer dots below art pixel size unless divided by `pixel_scale`.
- **Leaving silhouette clip/ghost active at `amount == 0`:** Always disable `clip_children` and hide the single child ghost when `amount == 0`.

### Verification Checklist
- [ ] Feet level with or in front of `base_y`: stays off. `1 px` behind + covered: turns on.
- [ ] Inside object bounding box over transparent corner (`0` opaque pixels): stays off.
- [ ] `3 / 12` cover points hidden: on; `2 / 12`: off.
- [ ] At `60 fps` (`ease_time = 0.2`): `amount == 0.5` at frame `6`, `1.0` at frame `12`, `0.0` after `12` false frames.
- [ ] `DITHER` / `CUTOUT` add `0` off-palette colors and `0` half-transparent pixels; `SILHOUETTE` adds `1` flat color (calm or alarm red) clipped strictly to object pixels.
- [ ] Two objects, character behind only one: only the occluding object opens.
- [ ] `fade_to = 1.0` or `radius = 0` matches the plain scene pixel-for-pixel.

---

## Integrated Skillset (sub-skills, scripts & tools)


| Sub-skill | Use it for |
|---|---|
| [`2d-see-through`](see-through-guide.md) | Implement 2D see-through occlusion effects (fade, Bayer 4x4 dither, dithered fade, cutout, silhouette, or 1px outline) when a player walks behind trees, walls, or roofs. |
| [`2d-see-through-auditor`](see-through-auditor.md) | Audit a 2D game project before adding see-through occlusion effects. |
| [`2d-see-through-qa`](see-through-qa.md) | Verify and test 2D see-through occlusion implementations (fade, dither, dithered fade, cutout, silhouette, outline). |

## Module Files

Related references: [see-through-acceptance](see-through-acceptance.md), [see-through-agent-prompt](see-through-agent-prompt.md), [see-through-algorithm](see-through-algorithm.md), [see-through-auditor](see-through-auditor.md), [see-through-engine-porting-guide](see-through-engine-porting-guide.md), [see-through-engines](see-through-engines.md), [see-through-guide](see-through-guide.md), [see-through-modes-and-tuning](see-through-modes-and-tuning.md), [see-through-pitfalls-and-checklist](see-through-pitfalls-and-checklist.md), [see-through-pitfalls](see-through-pitfalls.md), [see-through-project-fit](see-through-project-fit.md), [see-through-qa](see-through-qa.md).

Scripts: `scripts/seethrough_alpha_bitmask_generator.py`, `scripts/seethrough_bayer_dither_simulator.py`, `scripts/seethrough_radius_scaler.py`, `scripts/seethrough_spritesheet_border_checker.py`, `scripts/test_seethrough.py`.

Templates and data: `tools/see-through-SeeThrough2D.cs`, `tools/see-through-SeeThroughDither.shader`, `tools/see-through-SeeThroughFlat.shader`, `tools/see-through-SeeThroughFlatColor.shader`, `tools/see-through-SeeThroughOccluder.cs`, `tools/see-through-SeeThroughOutline.shader`, `tools/see-through-SeeThroughOutline.skillset.shader`, `tools/see-through-SeeThroughWindow.hlsl`, `tools/see-through-SeeThroughWindow.shader`, `tools/see-through-flat_color.frag`, `tools/see-through-flat_color.gdshader`, `tools/see-through-outline.gdshader`, `tools/see-through-outline_1px.frag`, `tools/see-through-presets.json`, `tools/see-through-see-through.mjs`, `tools/see-through-see-through.test.mjs`, `tools/see-through-see_through.gd`, `tools/see-through-see_through.gdshader`, `tools/see-through-see_through_debug_cycler.gd`, `tools/see-through-see_through_dither.frag`, `tools/see-through-see_through_math.gd`, `tools/see-through-see_through_scaled.gdshader`.

## Source

The technique comes from SpriteCook's guide [2D see-through: fade, dither, cutout, silhouette](https://www.spritecook.ai/blog/2d-see-through-fade-dither-cutout-silhouette). Read it for pictures and demos.
