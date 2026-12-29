# Additive Blending for 2D Fire, Magic and Glow

Use this when fire, spells or projectiles look like colored paper. Effects that give off light should add to the background instead of covering it.

> Credit: technique and tested values from SpriteCook's guide [Additive blending for fire, magic and glow](https://www.spritecook.ai/blog/additive-blending-2d-fire-magic-glow), which has a video and a Godot demo.

Decide importance, hit area and value first with [vfx-readability](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/vfx-readability.md).

## Pick the blend

| Blend | Result | Use for |
|---|---|---|
| Normal | `behind * (1 - a) + color * a` | Smoke, dust, shadows, characters, anything with dark outlines |
| Additive | `behind + color * a` | Light-emitting effects on dark backgrounds |
| Premultiplied with cover | `behind * (1 - a * cover) + color * a` | Light-emitting effects on bright backgrounds |

`cover` slides from additive (0) to normal (1). Start at 0.35 in bright levels and use 0.5 to 0.7 on a pale sky or when the effect matches the background's hue. Set it per level, for the brightest area the effect crosses.

```text
c = texture(uv) * particle_color        # not premultiplied yet
out.rgb = c.rgb * c.a
out.a   = c.a * cover                   # blend: One, OneMinusSrcAlpha
```

## Colors

Overlap makes the hot core, so never pick white as the particle color.

- Fire, edge to core: `(0.55, 0.07, 0.04)`, `(0.80, 0.16, 0.04)`, `(1, 0.40, 0.07)`, `(1, 0.66, 0.22)`.
- Blue `(0.1, 0.35, 1)` heats to light cyan. Purple `(0.55, 0.15, 1)` heats to pink. Pure red stays red, so give it a little green.
- Particle opacity about 0.6. If the middle is one white blob, lower opacity first.

## Engines

- **Godot:** `CanvasItemMaterial` with `BLEND_MODE_ADD` on the node's own material slot, or a `canvas_item` shader with `render_mode blend_premul_alpha`.
- **Unity:** `Blend SrcAlpha One`, or `Blend One OneMinusSrcAlpha` for the cover shader.
- Linear or HDR blending changes the result. Tune in the setting you ship.

## Work order

List the effects to switch and the ones to leave, and get approval. Keep the old blend mode and colors behind one switch.

## Check

- Six orange `(1, 0.40, 0.07)` puffs at 0.5 opacity over `(0.05, 0.07, 0.11)` give about `fc6512` with normal and `ffff52` with additive blending. Allow 4 of 255 for rounding.
- Drawing additive particles in another order gives the same picture.
- Cover 0 equals additive and cover 1 equals normal.
- Fading out leaves no glow and no dark patch.
- Shape and color still read in the brightest level.
- No full-screen white flashes.
