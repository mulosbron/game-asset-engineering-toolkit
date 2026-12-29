# VfxSmith: Pixel Effect and Scene Skills

[vfxsmith-skill](https://github.com/seraseraqqq/vfxsmith-skill) holds three agent skills for pixel art games, with their own scripts. MIT license. The same project runs a remote MCP server with a free and a paid catalog.

Checked by reading version 1.1.1's skills and code. Nothing was installed or run for this page.

## What is in it

| Skill | Makes | Needs |
|---|---|---|
| `pixel-vfx-author` | Effects in code, split into parts that can be switched off, plus a matching fighter animation | Node.js 18 or later, no packages |
| `pixel-scene-craft` | Playable isometric or 3/4 top-down scenes | Python 3.10 or later, Pillow, NumPy, **and an image generator** |
| `pixel-sidescroller-craft` | Side-view parallax scenes, up to 2304 x 756 | The same |

The scene skills cut up painted pictures. They do not paint them, so ask which image tool to use and what it may cost.

## Choose

| Need | Use |
|---|---|
| A common effect right now | [pixelfx](pixelfx.md), which is already local. VfxSmith builds on it |
| A family of attacks that share one look, or an effect tied to a character's moves | `pixel-vfx-author` |
| Top-down particles and bloom | [vfx-forge](vfx-forge.md) |
| 3D effects | [tsubunova](tsubunova.md) |
| A layered map from this toolkit's own tools | [generate2dmap](generate2dmap.md) |
| A painted scene whose moving parts become separate files | the scene skills |

## Set up, only after the user agrees

Clone it outside the game project and read the chosen `SKILL.md` there. The effect skill needs the repository's `runtime/` and `tools/` folders, so copying the skill folder alone is not enough.

```powershell
git clone https://github.com/seraseraqqq/vfxsmith-skill.git
```

## Effect workflow

Run these from the folder that holds the clone:

```powershell
node vfxsmith-skill/tools/new.mjs my-effects/frost-nova
node vfxsmith-skill/tools/check.mjs my-effects/frost-nova.js
node vfxsmith-skill/tools/render.mjs my-effects/frost-nova.js --act --sheet --separate --contact --rig-json
```

Effect paths count from the clone, not from your current folder. Sheets land in its `dist/` folder, so copy the results into the game project.

1. Split the effect into 2 to 10 named parts, for example blade, sparks, smoke and cracks. With all parts off, nothing may be drawn.
2. End an effect by its shape: the tail catches the head, rings break into arcs, embers cool. Do not fade solid shapes with transparency, which leaves a checkerboard.
3. Build follow-up attacks from the first effect's parts, so a move set looks like one family.
4. Give the effect's path to the rig. It returns a matching fighter motion with hit stops.
5. Look at the contact sheet yourself. The automatic check finds technical faults, not a dull effect.

Output: a transparent PNG sheet, JSON with frame timing, separate color and glow sheets, and `rig-binding.json` with hand, foot and weapon tip positions for every frame. Draw the glow sheet additively, as in [additive-blending-2d](additive-blending-2d.md).

## Scene rule worth keeping

Anything that moves is its own transparent file, and the background holds only what never moves. Waterwheels, water, flags, trees and lamps become 24-frame loops, and their pixels are removed from the background. Otherwise a frozen copy shows behind the moving one. Use the PNG strips in an engine, because GIF is limited to 255 colors plus transparency and is mainly for preview.

## Remote MCP server

`https://vfxsmith.com/mcp` needs a VfxSmith account and sign-in. According to its README:

- 245 effects are free under MIT, and more than 618 belong to paid packs.
- Recoloring and switching parts costs no credits. Generating an effect costs 5 to 16.
- It exports Godot 4 and Unity 2D packages.

Let the user sign in. Check the current terms, and confirm the price before any call that spends credits. The local skills work without it.

## Check

- The effect reads at game size on the darkest and brightest level.
- Contact frame, hit stop and damage happen on the same frame.
- Palette and pixel size match the game's own sprites.
- Hide each moving scene file: no leftover copy and no hole may remain.
