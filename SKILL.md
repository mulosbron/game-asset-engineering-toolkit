---
name: game-asset-engineering-toolkit
description: "Game asset and game production toolkit with two pipelines: a pixel art and sprite pipeline (generation, cleanup, animation, normals, VFX, shaders and pixel-perfect engine setup) and a 3D asset pipeline (Blender build, rigging, image-to-3D, GLB optimization and style harmonizing). Also holds game design references, engine and library references, offline asset catalogs and links to three ready-made skill collections. Use when making a new game, improving an existing one, or producing a single sprite, tileset, effect or 3D model."
---

# Game Asset Engineering Toolkit

One toolkit, two production pipelines. Pipeline 1 turns an idea, a photo or a 3D render into clean, animated, engine-ready pixel art. Pipeline 2 turns a brief, an image or a found model into a real-size, rigged, optimized 3D asset. Design, engine and library references support both.

Game feel (hit stop, jump feel, camera, i-frames, health bars, flocking) lives in [game-experience-engineering-toolkit](https://github.com/mulosbron/game-experience-engineering-toolkit). Maps, tiles, levels, water shorelines and field of view live in [procedural-world-engineering-toolkit](https://github.com/mulosbron/procedural-world-engineering-toolkit). This toolkit points to them instead of repeating them.

## Working Modes

Pick the mode before opening any reference.

| Mode | When | Start with |
|---|---|---|
| New game | The user has an idea, a reference image or a genre and nothing playable yet | [game-director](agents/game-director.md), then [fantasy-first-design](references/fantasy-first-design.md) and [minigame-workflow](references/minigame-workflow.md) |
| Improve a game | A playable build exists and something feels off, looks inconsistent or runs slowly | [game-director](agents/game-director.md), then [game-build-audit](references/game-build-audit.md), [playtest](references/playtest.md), [sakurai-design-review](references/sakurai-design-review.md) or [minigame-qa](references/minigame-qa.md) |
| One asset | The user wants a single sprite, sheet, tileset, effect, shader or model | Go straight to the pipeline agent: [pixel-2d-pipeline](agents/pixel-2d-pipeline.md) or [asset-pipeline-3d](agents/asset-pipeline-3d.md) |

Every game that needs map, level or scene layout also gets its own single-file HTML level editor that places asset stand-ins and exports data the real game loads. The layout tools for that are in procedural-world-engineering-toolkit.

## Agent Routing

| Agent | Owns |
|---|---|
| [game-director](agents/game-director.md) | Triage, mode choice, routing to the other agents |
| [pixel-2d-pipeline](agents/pixel-2d-pipeline.md) | Pipeline 1 end to end, from brief to engine import |
| [pixel-character-creature-forge](agents/pixel-character-creature-forge.md) | Characters, creatures, LPC bodies, sprite sheets and 2D rigs |
| [pixel-cleanup-normals-pipeline](agents/pixel-cleanup-normals-pipeline.md) | Grid snapping, palette lock, background removal, normals, UV skins |
| [vfx-shaders-juice-specialist](agents/vfx-shaders-juice-specialist.md) | Pixel VFX, post effects, CRT, LUT day and night, environment shaders |
| [asset-pipeline-3d](agents/asset-pipeline-3d.md) | Pipeline 2 end to end, from brief to GLB in engine |
| [model-and-material-forge](agents/model-and-material-forge.md) | Blender builds, image-to-3D, rigging, procedural materials, motion capture |
| [asset-harmonizer-specialist](agents/asset-harmonizer-specialist.md) | Making mixed-source 3D assets look like one game |
| [asset-scout](agents/asset-scout.md) | Searching local catalogs before generating anything new |
| [platformer-specialist](agents/platformer-specialist.md) | Platformers and metroidvanias |
| [topdown-rpg-roguelike-specialist](agents/topdown-rpg-roguelike-specialist.md) | Top-down action, RPG and roguelike games |
| [fake-3d-hd2d-specialist](agents/fake-3d-hd2d-specialist.md) | Sprite stacking, HD-2D, billboard characters and retro FPS (2.5D) |
| [isometric-specialist](agents/isometric-specialist.md) | Isometric conversion and isometric scenes |
| [world-physics-engine-specialist](agents/world-physics-engine-specialist.md) | 3D worlds, physics, navigation and native engine libraries |
| [web-multiplayer-specialist](agents/web-multiplayer-specialist.md) | Browser games, WebGPU engines and multiplayer servers |
| [level-qa-playtest-specialist](agents/level-qa-playtest-specialist.md) | Level checks, playtest sessions and balance passes |
| [game-feel-qa](agents/game-feel-qa.md) | Game feel audits, routed to game-experience-engineering-toolkit |

## Pipeline 1: Pixel Art and Sprites

Stages run in order. Skip a stage only when its output already exists.

1. **Find before you make.** Search the offline catalogs with `python scripts/asset_search.py --help` and [pixel-asset-manager](references/pixel-asset-manager.md), [pixel-art-atlas](references/pixel-art-atlas.md) or [lpc-character-generator](references/lpc-character-generator.md).
2. **Generate.** Stills, sheets and clips with [generate2dsprite](references/generate2dsprite.md), routed through [generate2dmedia](references/generate2dmedia.md). Maps and scene plates with [generate2dmap](references/generate2dmap.md). Animation from one master still with [video2dsprite](references/video2dsprite.md). Other generators: [sprite-gen](references/sprite-gen.md), [claude-pxl](references/claude-pxl.md), [ink-studio](references/ink-studio.md), [creature-gen](references/creature-gen.md), [tdsm](references/tdsm.md). Code-drawn art as a last resort: [codeart2d](references/codeart2d.md).
3. **Convert.** Renders, photos and concept art into pixel art with [image-to-pixel](references/image-to-pixel.md). Flat art to 2:1 isometric with [flat2iso](references/flat2iso.md). Fake 3D from slices with [sprite-stacking](references/sprite-stacking.md).
4. **Clean up.** Snap to a real pixel grid and lock the palette with [pixel-snapper](references/pixel-snapper.md), [spritefusion-pixel-snapper](references/spritefusion-pixel-snapper.md) or [xprite-pixelate](references/xprite-pixelate.md). For work inside Aseprite, use the [pixel-purifier](references/pixel-purifier.md) extension, installed on demand. Remove backgrounds with [backgroundremover](references/backgroundremover.md). Pull sprites out of a full AI scene with [sprite-scene-extractor](references/sprite-scene-extractor.md).
5. **Animate and rig.** [pixelorama](references/pixelorama.md) for frame work, [rigby2d](references/rigby2d.md) for skeletal 2D, [game-uv-mapped-sprites](references/game-uv-mapped-sprites.md) for repaintable skins, [godot-fake-3d-character](references/godot-fake-3d-character.md) for billboard characters, [hd2d-billboards](references/hd2d-billboards.md) for the HD-2D look with a tilted camera.
6. **Light.** Normal maps with [spritefusion-sprite-normals](references/spritefusion-sprite-normals.md) or `python scripts/normal_map_gen.py --help`.
7. **Effects.** Procedural VFX with [vfx-forge](references/vfx-forge.md), [pixelfx](references/pixelfx.md) and [pixel-composer](references/pixel-composer.md). Decide importance, hit area, value and color first with [vfx-readability](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/vfx-readability.md).
8. **Engine setup and shaders.** [pixel-perfect](references/pixel-perfect.md) first, then [pixel-art-rotation](references/pixel-art-rotation.md) for sprites that turn to any angle, [godot-pixel-pipeline](references/godot-pixel-pipeline.md), [crt-shader](references/crt-shader.md), [pixel-postfx](references/pixel-postfx.md), [pixel-art-day-night-lut](references/pixel-art-day-night-lut.md), [pixel-art-pond-water](references/pixel-art-pond-water.md), [pixel-art-screen-transitions](references/pixel-art-screen-transitions.md), [pixel-art-snow-and-ice](references/pixel-art-snow-and-ice.md), [pixel-art-wind-trees](references/pixel-art-wind-trees.md), [interactive-tall-grass](references/interactive-tall-grass.md), [trail-texture-2d](references/trail-texture-2d.md), [see-through](references/see-through.md), [pixel-potion-liquid-slosh](references/pixel-potion-liquid-slosh.md), [loot-window](references/loot-window.md), [color-cycled-lava](references/color-cycled-lava.md) for flowing lava, [additive-blending-2d](references/additive-blending-2d.md) for glowing effects, [sprite-shadows-2d](references/sprite-shadows-2d.md) for ground shadows, [radiance-cascades-2d](references/radiance-cascades-2d.md) for full 2D lighting, [mode-7-floor](references/mode-7-floor.md) for racing floors and [sprite-stacking-3d-rotation](references/sprite-stacking-3d-rotation.md) for stacks that roll and pitch.
9. **Release extras.** [seam-carving-pixel-art](references/seam-carving-pixel-art.md) fits one scene to every store capsule, and [playable-screenshots](references/playable-screenshots.md) hides a small game state in the picture.

The generate2d, video2dsprite and codeart2d modules share one helper set: `scripts/forge_core.py`, `scripts/forge_av.py`, `scripts/forge_hibit.py`, `scripts/forge_index.py`, `scripts/forge_matte.py`, `scripts/forge_nav.py`, `scripts/forge_palette.py`, `scripts/forge_pixelgrid.py` and `scripts/forge_schema.py`, with the JSON contracts `tools/forge-common.schema.json`, `tools/forge-host.schema.json`, `tools/forge-sprite.schema.json`, `tools/forge-map.schema.json`, `tools/forge-media.schema.json`, `tools/forge-video.schema.json` and `tools/forge-codeart.schema.json`.

Texture import rules for Godot are in [godot-pixel-texture-guide](references/godot-pixel-texture-guide.md), with the long form in [godot-pixel-texture-guide-full](references/godot-pixel-texture-guide-full.md).

## Pipeline 2: 3D Assets

1. **Find before you make.** Local catalogs for Amazon Berkeley Objects, ThreeJS Assets and Sand3D: `python scripts/abo_manager.py --help`, `python scripts/threejsassets_manager.py --help`, [sand3d-to-roblox](references/sand3d-to-roblox.md). Online: rigged and animated humanoid characters, plus game UI screens for reference, in [opengame-databases](references/opengame-databases.md).
2. **Create.** Real-size Blender builds with [blender-kiln](references/blender-kiln.md), live Blender through [mcp-for-blender](references/mcp-for-blender.md), procedural props with [polyspoon](references/polyspoon.md), voxels with [voxl](references/voxl.md), image-to-3D with [triposr](references/triposr.md) and [mesh-splatting](references/mesh-splatting.md), code-built scenes with [build-67js-scene](references/build-67js-scene.md). When modeling toward a reference image, measure every round with [render-compare](references/render-compare.md) instead of judging by eye.
3. **Materials.** Procedural PBR with [material-maker](references/material-maker.md).
4. **Rig and animate.** Auto rigging with [unirig](references/unirig.md), motion capture with [freemocap](references/freemocap.md), scene animation with [pro-3d-animator](references/pro-3d-animator.md). One MCP server for rigging, VFX and pixel tools: [gamedev-vfx-rig-mcp](references/gamedev-vfx-rig-mcp.md).
5. **Harmonize.** Make mixed sources look like one game with [asset-harmonizer](references/asset-harmonizer.md).
6. **Optimize and ship.** Shrink, validate and prepare GLB files with [glb-forge](references/glb-forge.md). Render stills and video with [render-67js-media](references/render-67js-media.md).

For 3D effects built, previewed and exported by the agent through MCP, or ready-made effect sheets, use [tsubunova](references/tsubunova.md). For pixel art attacks that share one look or follow a character's moves, and for painted scenes with separate moving parts, see [vfxsmith](references/vfxsmith.md). For free animated icons and props use [pixel-grove](references/pixel-grove.md), and for a prototype whose effects, retro sounds, tiles and characters share one palette use [opengamekit](references/opengamekit.md). For realistic objects with mass and joints use [simready-assets](references/simready-assets.md), for one 3D object shown as pixel art in a browser use [dotta-experiments](references/dotta-experiments.md), and for a small Game Boy style RPG made without code use [pixelquest-studio](references/pixelquest-studio.md). For hand-drawn torch, campfire and waterfall loops read [pixel-art-fire-and-waterfall](references/pixel-art-fire-and-waterfall.md), for smooth sword slashes [slashfx](references/slashfx.md), for character motion taken from video [opensprite](references/opensprite.md), and for a new game built from sprite stacks [susuki](references/susuki.md).

To find, place and credit free art through MCP, use [game-assets-mcp](references/game-assets-mcp.md). For tiny web sounds and Japanese voice lines see [sound-and-voice-generators](references/sound-and-voice-generators.md), for visual novels [visual-novel-engines](references/visual-novel-engines.md), and for toon shading or MMD files [anime-3d-look](references/anime-3d-look.md). Before adding a popular tool, check its use and license in [game-tool-stack](references/game-tool-stack.md).

When a 3D prop looks like plastic, copied or floating, read [believable-3d-details](references/believable-3d-details.md) before asking for more resolution. For generated bark, rock and ground materials see [mapsynth](references/mapsynth.md), for turning a 3D file into rotating pixel slices [ply2d](references/ply2d.md), for a pixel weapon from one picture [pixel-forge](references/pixel-forge.md), and for making models locally, with only licenses that allow commercial games, [local-image-to-3d](references/local-image-to-3d.md). For a large Blender scene built in stages, with approval before heavy or paid work, use [staged-blender-worlds](references/staged-blender-worlds.md).

For levels, damage, prices and other formulas start with [game-number-design](references/game-number-design.md), and for money and materials with [game-economy-model](references/game-economy-model.md). For painted isometric places and stepped water see [pixel-barista](references/pixel-barista.md), for agent work on Aseprite files [aseprite-mcp](references/aseprite-mcp.md), for branching stories as text [ink-stories](references/ink-stories.md). Before using ComfyUI pictures in a game that earns money, read [comfyui](references/comfyui.md).

Before making assets for an isometric pixel game, set one ruler with [isometric-pixel-scale](references/isometric-pixel-scale.md). For clothes that players change see [paper-doll-clothing](references/paper-doll-clothing.md), for people on chairs, at counters and in doors [seated-characters-and-furniture](references/seated-characters-and-furniture.md).

## Design References

[fantasy-first-design](references/fantasy-first-design.md), [rules-of-play-design-foundations](references/rules-of-play-design-foundations.md), [game-engineering](references/game-engineering.md), [crafting-systems](references/crafting-systems.md), [iterative-balance-tuning](references/iterative-balance-tuning.md), [playtest](references/playtest.md), [playtest-before-players](references/playtest-before-players.md), [player-guidance](references/player-guidance.md), [loot-fairness](references/loot-fairness.md), [coop-rejoin](references/coop-rejoin.md), [gamedev-craft](references/gamedev-craft.md), [sakurai-design-review](references/sakurai-design-review.md), [sustainable-indie-dev](references/sustainable-indie-dev.md), [new-game-developer](references/new-game-developer.md), [minigame-workflow](references/minigame-workflow.md), [minigame-qa](references/minigame-qa.md), [reference-to-game](references/reference-to-game.md), [game-ai-adversarial-search](references/game-ai-adversarial-search.md) and [game-autoresearch](references/game-autoresearch.md).

## Engine and Library References

These are reference notes for third-party engines and libraries. Each links to its upstream project; a local clone may sit in `libraries/`.

| Area | References |
|---|---|
| Godot | [godot](references/godot.md), [godot-jolt](references/godot-jolt.md), [godot-mcp](references/godot-mcp.md), [limboai](references/limboai.md), [dialogic](references/dialogic.md), [phantom-camera](references/phantom-camera.md), [visual-novel-engines](references/visual-novel-engines.md) |
| Native C++ | [the-forge](references/the-forge.md), [jolt-physics](references/jolt-physics.md), [ozz-animation](references/ozz-animation.md), [recastnavigation](references/recastnavigation.md), [effekseer](references/effekseer.md) |
| Web | [forgeax-engine](references/forgeax-engine.md), [web-2d-games](references/web-2d-games.md), [three-quarks](references/three-quarks.md), [yuka](references/yuka.md), [colyseus](references/colyseus.md) |
| Agentic game builders | [opengame](references/opengame.md), [opengame-studio](references/opengame-studio.md), [ohmygame-studio](references/ohmygame-studio.md) |
| Unity | [unity-mcp](references/unity-mcp.md), [unreal-mcp](references/unreal-mcp.md) |
| Tool choice and licenses | [game-tool-stack](references/game-tool-stack.md) |

## Third-Party Skill Collections

Three large collections are linked, not copied. Local clones sit in the git-ignored `libraries/` folder:

- `libraries/blender-skills`: 94 Blender specialist skills driven through [Blender MCP](https://github.com/ahujasid/blender-mcp). Upstream: <https://github.com/arjun988/blender-skills>.
- `libraries/awesome-gamedev`: about 80 engine, genre and shipping skills behind one router. Upstream: <https://github.com/gamedev-skills/awesome-gamedev-agent-skills>.
- `libraries/claude-code-game-studios`: 78 studio production skills. Upstream: <https://github.com/Donchitos/Claude-Code-Game-Studios>.

Open a collection's router only when the task needs it, and read one sub-skill at a time.

## Local Libraries and Assets

`libraries/`, `assets/`, `.polyspoon/` and `node_modules/` stay on disk and out of git so nothing is downloaded twice. Upstream URLs and commits are in [third-party notices](tools/third-party-notices.md); asset sources, licenses and rebuild commands are in [asset sources](references/asset-sources.md). Scripts write to `out/` under the current folder.

## Main Scripts

Every script supports `--help`. Module scripts are listed in their reference.

| Script | Use |
|---|---|
| `scripts/asset_search.py` | Search all local catalogs |
| `scripts/abo_manager.py`, `scripts/threejsassets_manager.py`, `scripts/sand3d_manager.py`, `scripts/sand3d_builder.py` | 3D asset catalogs, downloads and Sand3D rebuilds |
| `scripts/pixel_atlas_manager.py`, `scripts/lpc_character_builder.py`, `scripts/creature_gen.py` | Pixel art datasets, LPC characters, procedural creatures |
| `scripts/image_to_pixel.py`, `scripts/pixel_snapper.py`, `scripts/xprite_pixelate_tool.py` | Conversion and grid cleanup |
| `scripts/sprite_slicer.py`, `scripts/sprite_stacker.py`, `scripts/normal_map_gen.py`, `scripts/flat2iso.py` | Sheets, stacks, normals, isometric |
| `scripts/vfx_forge.py`, `scripts/pixelfx_tool.py`, `scripts/pixel_composer_tool.py`, `scripts/effekseer_tool.py` | Effects |
| `scripts/pixel_perfect.py`, `scripts/godot_pixel_tool.py`, `scripts/crt_shader.py`, `scripts/see_through.py`, `scripts/wind_trees.py`, `scripts/loot_window.py` | Engine setup and shader export |
| `scripts/blender_kiln.py`, `scripts/glb_forge.py`, `scripts/polyspoon_tool.py`, `scripts/voxl_client.py` | 3D build and optimization |
| `scripts/render_compare.py` | Render against reference: silhouette IoU, heatmap, crops, multi-angle sheet |
| `scripts/unirig_tool.py`, `scripts/freemocap_tool.py`, `scripts/gamedev_vfx_rig_mcp.py` | Rigging, motion capture, MCP server |
| `scripts/asset_harmonizer.py` | 3D style harmonizing stages |
| `scripts/game_autoresearch_tool.py` | Game-playing policy research harness |
| `scripts/unpack_libraries.py` | Unpack archived local libraries |
| `scripts/validate_toolkit.py`, `scripts/test_toolkit.py` | Toolkit checks |

```bash
python scripts/validate_toolkit.py --root .
python scripts/test_toolkit.py
```
