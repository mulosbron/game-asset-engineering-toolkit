# OpenGame Databases: Rigged 3D Characters and Game UI Screens

Two free online databases from [opengame.io](https://opengame.io). Both answer over MCP, a JSON API and a CLI without an account or key. This is not the web game framework in [opengame](opengame.md) or the skill in [opengame-studio](opengame-studio.md).

| Database | What it holds | Use it for |
|---|---|---|
| [Game Character Database](https://opengame.io/gcd) | 2,375 rigged humanoid characters as GLB and FBX, 168 shared animations | A playable character, NPC or enemy in a prototype or a finished game |
| [Game UI Database](https://opengame.io/gui) | 15,112 screens in 1,574 sets, plus a short clip per set | Visual reference before designing a HUD, menu, inventory or settings screen |

Counts, terms and addresses were read on 2026-12-29. Check the license again before a release.

## License first

| | Characters | UI screens |
|---|---|---|
| Use in a commercial game | Yes, no credit needed | Yes, no credit needed |
| Change it | Yes | Yes |
| Share the raw files | **No, not even for free** | Yes, with the license and `NOTICE.md`. Never sell the pictures themselves |
| Full text | [Characters license](https://github.com/opengamehq/game-character-database/blob/main/LICENSE.md) | [UI license](https://github.com/opengamehq/game-ui-database/blob/main/LICENSE.md) |

Rules that follow from it:

- The characters are free to use but are **not CC0 or open source**. Do not put them in a project that accepts only CC0 assets.
- Never commit character or animation files, changed or not, to a public repository, template, asset pack or dataset. Keep them in a git-ignored folder and ship them only inside the built game.
- Each UI set names a released game that inspired it. The license gives no rights in that game. Take layout, hierarchy and spacing ideas, and do not copy its logo, names, characters or signature art.
- The API marks the UI pictures and clips as AI generated (`generated_with`). Check the store's AI disclosure rules before shipping one as it is.
- Record the source, slug, license link and download date in the project's `CREDITS.csv` or `LICENSES.txt`, even though credit is not required.

## Connect

Adding an MCP server changes the user's agent settings, so ask first. The API works without it.

```bash
claude mcp add --transport http opengame-game-character-database https://characters.opengame.io/mcp
claude mcp add --transport http opengame-gui https://gui.opengame.io/mcp
```

| Server | Tools |
|---|---|
| Characters | `search_characters`, `get_character`, `list_animations`, `get_animation`, `list_types` |
| UI | `search_screens`, `search_sets`, `get_set`, `get_screen`, `get_gameplay_video`, `list_types` |

Without MCP:

```bash
curl "https://characters.opengame.io/v1/characters?q=knight&style=anime&limit=12"
curl "https://gui.opengame.io/v1/search?type=inventory&style=pixel-art&limit=12"
npx @opengamehq/cli characters get <slug> --animated --out ./hero
npx @opengamehq/cli gui search inventory --style pixel-art
```

Keep `limit` small. The full `catalogue.json` and `llms.txt` files are large, so do not load them into context.

## Add a character

1. Search local catalogs with `scripts/asset_search.py` first, then search here by style, genre, role or body type. Call `list_types` for valid filter values.
2. Show the user two or three candidates with their picture and page link before downloading.
3. Pick the file for the engine:

| Target | File |
|---|---|
| Godot, Blender, Three.js, Babylon.js | `model_with_animations`: one GLB with every clip inside |
| Unity, Unreal | `fbx`: a zip with the FBX and textures, plus one FBX per animation. In Unreal, flip the green channel of the normal map |
| A web page where size matters | `small`: needs Draco and WebP support, so Unity, Unreal and Godot cannot open it |

4. Expect a 1.8 m tall character that stands on the ground and faces +Z, with Mixamo bone names. Animations match by bone name and loops stay in place, so move the character in code.
5. Inspect the GLB with `scripts/glb_forge.py`, remove unused clips, then match it to the other assets with [asset-harmonizer](asset-harmonizer.md). Six art styles exist, so keep to one per game.

A model that is already rigged does not need [unirig](unirig.md).

## Use the UI screens

1. Define the screen's job, the information it must show and the input device before searching.
2. Search by screen type and art style, then read one full set with `get_set` so every screen shares one language.
3. Look at two or three screens. Write down what to borrow: layout zones, reading order, contrast, how states are shown.
4. Build the screen in the engine with your own art, fonts and text. Do not paste the reference picture in as a background.
5. Check it at the real resolution, with the longest localized text and with a controller. A good-looking still does not prove that a screen is usable.

## What was checked

The license texts, tool lists and one live search on each API were read. No character was downloaded or tested in an engine, so check the rig, scale and polygon count of the first one before building on it.
