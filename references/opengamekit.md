# OpenGameKit: Effects, Sounds, Tiles and Sprites from One CLI

[OpenGameKit](https://github.com/selimagirel/OpenGameKit) generates matching pixel art effects, retro sounds, auto-tiling terrain and animated characters from presets and a seed. It runs locally without an API key or package install. MIT license for the software. It is **not** related to the [OpenGame databases](opengame-databases.md).

Checked by reading version 0.1.0's documentation, skills and main code. Not installed or run for this page. It is a new project, so expect changes.

## What it makes

| Studio | Presets | Output |
|---|---|---|
| OpenFX | 133 | Attacks and spells, 27 weapons, 43 HUD parts, 7 nine-slice packs, 36 screens at 320 x 180 |
| OpenSFX | 72 | Retro sounds as 48 kHz WAV, with seeded variations |
| OpenTile | 13 | 47-tile terrain and 5 level generators, for Tiled and Godot 4 |
| OpenSprite | 5 characters in its README, more in its skill | Sheets plus `atlas.json` with hand and weapon tip positions per frame |

## When to use it

- A prototype or jam game that needs effects, sounds, tiles and characters in **one palette**.
- Retro sound effects with seeded variations.
- A slash that must sit on the sword tip: the sprite's `weapon-tip` position and the effect come from the same kit.

For one effect try [pixelfx](pixelfx.md). For an attack family use [vfxsmith](vfxsmith.md). For custom characters use [generate2dsprite](generate2dsprite.md).

## Set up, only after the user agrees

It needs Node.js 22.12 or later. Clone it outside the game project:

```sh
git clone https://github.com/selimagirel/OpenGameKit.git
cd OpenGameKit
node bin/ogk.mjs doctor
```

Three ways to use it:

- **CLI**, enough for most work. Nothing else is installed.
- **Its seven skills:** read the `opengamekit` skill in the clone first; it points to the other six. `ogk skills install` copies them into an agent's folder. Prefer a project folder over a global one, and ask first.
- **MCP server:** `claude mcp add --transport stdio opengamekit -- node <clone>/packages/mcp/src/index.ts`, with the full path. It offers searching, inspecting, generating, combining and validating.

## Workflow

```sh
node bin/ogk.mjs search "samurai slash" --json
node bin/ogk.mjs inspect openfx:attack/samurai-slash --style duskward --engine godot --json
node bin/ogk.mjs generate openfx:attack/samurai-slash --style duskward --seed 8421 --engine godot --output ./out/fx --json
node bin/ogk.mjs variations opensfx:movement/stone-step --count 6 --pitch-range 0.08 --seed 42 --output ./out/audio --json
node bin/ogk.mjs validate ./out --json
```

1. Fix pixel scale and palette first. There are 15 shared styles; use the same `--style` for everything.
2. Search and inspect before generating. Do not guess IDs.
3. Always pass `--seed`, and save the commands or a `gamekit.json` with the project so assets can be rebuilt.
4. Generate into a separate folder, look at the pictures and listen to the sounds, then copy the good ones into the game.
5. Make 4 to 6 variations of repeated sounds such as footsteps.
6. Connect effect, sound and damage to the same frame. `ogk compose player-sword-attack` gives timed events, but the combat logic stays yours.

Its level generators check that the exit can be reached. Locks and keys need their own test, as in [edgar-godot](https://github.com/mulosbron/procedural-world-engineering-toolkit/blob/main/references/edgar-godot.md).

## License trap: three characters are not free to redistribute

`onyx`, `sky` and `ruby`, the heroes in its pictures, are drawn artwork © Selim.py and marked `redistributable: false`. Do not ship them in a game or repository without the author's permission. The characters `ashen-knight`, `dusk-ranger`, `ember-wraith`, `fox` and `cat` are made in code under MIT.

Run `ogk inspect` on every character and read `license.redistributable` before exporting. Keep the MIT text with any of its code you ship.

## Check

- Everything shares one style and one pixel scale.
- `validate` passes, and someone has looked at and listened to the result.
- The slash stays on the weapon tip in every frame and both directions.
- No file comes from `onyx`, `sky` or `ruby`.
