# TsubuNova: 3D Effects Editor with MCP

[TsubuNova](https://github.com/HarukiExplorer/tsubunova) is an open-source 3D effects editor that runs in the browser. An agent can build, preview and export spells, slashes, explosions, beams and portals through its MCP server. MIT license.

Checked by reading version 5.1.0's documentation and server code. It was not installed or run for this page, so test an export in your engine before planning around it.

## Pick the route

| Need | Route |
|---|---|
| Finished 2D sheets now | `TsubuNova-Flipbooks.zip`, about 306 MB: 88 transparent sheets of 64 frames |
| A custom effect made by the agent | MCP server |
| The user wants to shape it by hand | Browser editor or the [online demo](https://tsubunova-demo.h72067341.workers.dev/) |
| Pixel art frames that match a palette | [pixelfx](pixelfx.md) or [vfx-forge](vfx-forge.md) first |
| Native C++ runtime | [effekseer](effekseer.md) |
| Web particles in Three.js | [three-quarks](three-quarks.md) |

It ships 256 parts, 88 combinations and 10 playable skills. "Skill" there means a game ability, not an agent skill.

## Engine requirements

| Export | Needs |
|---|---|
| Unreal | 5.8, C++ plugin |
| Unity | Unity 6. Choose Built-in, URP or HDRP at export and match the project |
| Godot | **4.8 .NET** and the .NET 10 SDK. Not for GDScript-only builds |
| PixiJS 3D | `pixi.js` 8.24 or later with `@pixi/3d` 0.2 |
| Flipbook | Any engine, from one fixed camera angle |

Check the project's engine version first. If it does not match, use a flipbook. Do not upgrade the engine for an effect.

## Install, only after the user agrees

1. Take a ZIP from the [releases page](https://github.com/HarukiExplorer/tsubunova/releases): `TsubuNova-Windows-x64.zip` includes Node, `TsubuNova-Node.zip` needs Node.js 22.15 or later. State name, size and source before downloading.
2. Compare it with `SHA256SUMS.txt` from the same release.
3. Extract it outside the game project and keep the folder together.
4. Register the MCP server, then restart the client. From the extracted Node ZIP:

```powershell
$node = (Get-Command node.exe).Source
$entry = (Resolve-Path -LiteralPath '.\mcp\server.mjs').Path
claude mcp add --transport stdio --scope user tsubunova -- $node $entry
```

For the Windows ZIP use `.\runtime\node.exe` and `.\app\mcp\server.mjs`. For Codex the last line is `codex mcp add tsubunova -- $node $entry`.

The server works over standard input and output and needs no API key. Two extras stay off until configured: MP4 export (`TSUBUNOVA_MCP_FFMPEG`) and local sound generation (`TSUBUNOVA_MCP_STABLE_AUDIO`, with its own model download and license). The editor's direct AI connections send project data to the provider and may cost money.

## Agent workflow

1. Settle importance, hit shape and colors with [vfx-readability](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/vfx-readability.md).
2. `tsubunova_capabilities` confirms the version and which tools exist.
3. Start from something close: `tsubunova_list_parts` then `tsubunova_compose`, or `tsubunova_skill` with a sample such as `thunder-lance` or `rime-arrow`.
4. Change it with `tsubunova_edit`. Layer indices start at zero. Every edit returns a **new ID**; use that one next, and keep the old one to go back.
5. Look at it: `tsubunova_preview`, `tsubunova_render_sequence` for timing, `tsubunova_preview_multiview` for a 3D camera. `tsubunova_variations` compares nine options.
6. Lower the cost with `tsubunova_detail_levels` or `tsubunova_optimize`, using `mobile`, `balanced` or `desktop`.
7. For an engine, run `tsubunova_plan_export`, then `tsubunova_export_godot`, `tsubunova_export_unity` or `tsubunova_export_ue`. Export all effects of a game together, because a new export replaces the library.

Units are seconds, centimeters and degrees with Z up. Exports land in `output/mcp/exports/` unless `TSUBUNOVA_MCP_DIR` is set.

Example, an ice bolt: take `rime-arrow`, set colors, size, charge time and particle count per layer, then change the guard and ground impact separately with `tsubunova_impact`.

## Flipbooks in a 2D game

`tsubunova_export_flipbook` takes `frames` 16, 36 or 64 and `tile` 128, 256 or 512, and writes `Atlas.png` with `Atlas.json`.

- The grid is square, row by row from the top left. 64 frames are 8 x 8.
- Play at the `fps` in the JSON and respect its `loop` value.
- Alpha is straight, not premultiplied, and bloom is already baked in. Do not add bloom again.
- Each cell has a 2 px gutter. Slice by full tiles, or use the `cells` rectangles. Turn mipmaps off if neighbors bleed.
- For additive drawing see [additive-blending-2d](additive-blending-2d.md).
- Sheets are smooth 3D renders. For a pixel art game, downscale to the game's resolution, limit the palette with [image-to-pixel](image-to-pixel.md) and drop frames. Check the result next to the game's own sprites.

## What it does not do

Damage, collision, hit timing, cooldowns and networking stay in the game's code. Align the damage moment with the visible impact. The skill pool holds up to eight shots.

## Licenses

- Code and project content: MIT. Keep the license text with exported runtime code.
- Built-in recordings: CC0, listed in the project's [sound credits](https://github.com/HarukiExplorer/tsubunova/blob/main/web/SOUND-CREDITS.md).
- Imported images, meshes and sounds, and generated sounds, need their own check.

## Check

- The effect reads at gameplay size against the darkest and brightest level.
- The visible edge matches the hit area.
- It plays once, ends clean and leaves nothing behind.
- Frame time is measured with the most copies the game will show.
