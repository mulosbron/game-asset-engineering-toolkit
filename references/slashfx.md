# slashfx: Sword Slashes from a Few Numbers

[slashfx](https://github.com/KanghyuckMoon/slashfx) by KanghyuckMoon draws a full sword slash in code and saves it as a transparent flipbook for Unity, Godot 4 or any engine. You choose a blade path and a material. MIT license, and the effects may be used in commercial games.

Checked by reading its documentation and file list. Not installed, and no effect was exported for this page.

## When to use it

| Need | Use |
|---|---|
| A smooth, painted looking slash that follows your sword animation | slashfx |
| A pixel art attack family with casting, flight and hit | [vfxsmith](vfxsmith.md) |
| Effects seen from every side in a 3D game | [tsubunova](tsubunova.md) |
| A ready pixel strip right now | [pixelfx](pixelfx.md) |

A slashfx sheet is a picture from **one direction**, by default from behind and above the player. If the camera moves around the fighter, it will look flat or wrong.

## Two ways to run it

- **Browser:** the [slash lab](https://moonswork.stream/slash-lab/#en) has a slider for every setting and saves a ZIP. Nothing to install, and the drawing happens on the user's machine. Best for a person choosing a look.
- **Command line:** best for agents and for many effects. It needs Rust 1.87 or later. There is no ready-made program to download, so install after the user agrees:

```sh
git clone https://github.com/KanghyuckMoon/slashfx
cd slashfx
cargo install --path .
slashfx flipbook --element fire --path spin --out my_slash
```

Elements: `fire`, `water`, `lightning`, `crystal`, `light`, `poison`, `shadow`. Paths: `sweep`, `spin`, `rising`, `falling`, `overhead`.

## Make a new element

An element is only seven numbers and a few colors in a text file. There is no "fire" switch: the look follows from the numbers.

| Trait | Range | High value gives |
|---|---|---|
| `solidity` | 0 to 1 | Glass or ice, shards |
| `fluidity` | 0 to 1 | Streaked sheets, splashes, drops |
| `energy` | 0 to 1 | Lines of light, sparks |
| `weight` | -1 to 1 | Pieces fall. Negative values rise |
| `sharpness` | 0 to 1 | Points and jagged lines instead of round shapes |
| `glow` | 0 to 1 | Light. Low values turn to ink and smoke |
| `turbulence` | 0 to 1 | Ragged edges and curls |

Flames appear when `glow` x `turbulence` is above 0.5 and `weight` is below -0.25. Its author warns against a product between 0.4 and 0.5, which looks like neither body.

This is a good way to design any effect family: describe the material first, then the color.

## Workflow

1. Take the blade positions from the game's own attack animation and write them as path keys, 5 to 17 of them, each with grip and tip. The slash then fits the swing.
2. Copy the nearest element, change traits, then colors.
3. Run `slashfx check` with the path and element. It fails when the effect is cut off, burnt white or hides the fighters.
4. Export the flipbook. Use the `hit_seconds` value from its JSON for damage, sound and hit stop.
5. Add a short light in the engine at that moment, because the picture does not light the scene.

## Engine traps

- **Godot 4:** turn off **Fix Alpha Border** for the PNG and import again, or every glow gets blocky edges.
- **Unity:** set Non-Power of 2 to None, Max Size at least as large as the sheet and Compression to High Quality. Leave Alpha Is Transparency off.
- **Other engines:** blend with premultiplied alpha (`One, OneMinusSrcAlpha`), or export with `--alpha straight`.
- **Pixel art games:** the result is smooth. Shrink it to the game's pixel size and map it to the palette with [image-to-pixel](image-to-pixel.md), then look at every frame.

## Check

- The bright edge lies on the blade in every frame.
- Damage happens on the hit frame.
- No dark or blocky fringe on light and dark backgrounds.
- Enemy warnings stay visible through the effect.
