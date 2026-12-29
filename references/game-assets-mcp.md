# game-assets: Find, Place and Credit Free Game Art

[game-assets](https://github.com/Rare-Works/game-assets) by Rare Works is an MCP server and command line tool that searches many free sources, shows candidates, puts the chosen files into the project and records source and license. MIT license for the tool. Each asset keeps its own license.

Checked by reading its documentation on 2026-12-29. Not installed, and no asset was fetched for this page.

## When to use it

- Ordinary things: barrels, chests, walls, furniture, trees, icons, fonts, sounds, skies.
- Replacing gray boxes in a prototype quickly.
- A project where nobody wrote down where the art came from.

Search the local catalogs in [asset-sources](asset-sources.md) first, since they need no network. Spend generation budget on the hero, the key art and what makes the game special.

## Set up, only after the user agrees

It needs [uv](https://docs.astral.sh/uv/) and Python 3.12 or later.

```sh
claude mcp add game-assets -- uvx game-assets@latest
```

`@latest` runs whatever version is newest at each start. For a long project, write the version you tested instead.

Without an agent, a browser page lets the user look and pick:

```sh
uvx game-assets browse --project . --engine godot
uvx game-assets search "barrel" --kind model
```

Optional add-ons place models directly in an open Unity, Godot, Unreal or Blender scene. Poly Pizza and Sketchfab need the user's own free key. The user enters it, never the agent.

**Network:** search words go to the art sites, and once a day it checks for a new version. `GAME_ASSETS_NO_UPDATE_CHECK=1` stops the check. Its authors state that no project files are sent.

## Workflow

1. Set the style once: look, view, engine, tile size or triangle limit. It is saved for later sessions.
2. Name **one pack** as the base and search inside it first. One pack gives a consistent look, ten sites do not.
3. Look at the preview picture with the user before placing.
4. Place each asset in a named slot. The final art later goes to the same path, so code does not change.
5. Commit `game-assets.json` and `ASSET_CREDITS.md`.
6. Run its audit before release and copy the required lines to the credits screen.

It does not judge taste. Collision, scale, pivot and interaction are still your work. For matching mixed art see [asset-harmonizer](asset-harmonizer.md).

## License rules

- Only CC0 by default. CC BY only after the user says credit is fine.
- It refuses share-alike, GPL, non-commercial, no-derivatives and unclear licenses. Keep it that way.
- Many 3D results are AI-made. They are marked only when the maker says so. Ask the user, since some stores want this declared.
- A license check reads what the uploader wrote. Look twice at anything that resembles a known brand, character or game.

## A good first pack: KayKit Dungeon Remastered

[KayKit Dungeon Remastered](https://github.com/KayKit-Game-Assets/KayKit-Dungeon-Remastered-1.0) by Kay Lousberg has over 200 matching low poly dungeon parts and props: walls, floors, stairs, doors, chests, barrels and traps. License file read: **CC0**, commercial use allowed, credit welcome but not required.

- FBX, glTF and OBJ. Use glTF for Godot and web games.
- All share one 1024 x 1024 gradient texture, which can go down to 128 x 128. Keep one shared material, and the whole dungeon can be drawn in few batches.
- The parts are modular. Measure one wall and one floor, use that as the grid, and check seams before building a level.

Example request: "Use only KayKit Dungeon Remastered. Pick CC0 walls, stairs, chests and torches, show them first, then place them and record every source."

## Check

- Every shipped file has an entry in the two record files.
- All CC BY lines are visible in the game's credits.
- Models share scale, pivot and style next to the player character.
- No placeholder is left that the user wanted to replace.
