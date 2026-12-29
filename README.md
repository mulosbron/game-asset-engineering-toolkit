# Game Asset Engineering Toolkit

Helps you make game art that is ready for the engine, in two pipelines:

- **Pixel art and sprites:** generate, convert, clean up, animate, light and add effects, with every pixel kept crisp in the engine.
- **3D assets:** find, build, rig, match and optimize real-size models for Godot, Three.js and other engines.

It searches offline asset catalogs before it generates anything new.

## Try asking

- "Turn this concept art into a clean 32x32 walk cycle with a locked palette."
- "Find a free low-poly well before we model one."
- "Find a rigged knight we can use in a commercial game and add it to the project."
- "These models come from five different packs. Make them look like one game."
- "Model this character from my front and side views, and measure each round against them."
- "Shrink this GLB for the web without visible damage."
- "Set up my Godot project so the pixel art stops shimmering."

## Install

```bash
git clone https://github.com/mulosbron/game-asset-engineering-toolkit ~/.claude/skills/game-asset-engineering-toolkit
```

This is the Claude Code skills folder. For another agent that reads `SKILL.md`, clone into its skills folder instead. Then describe your task in plain language: [SKILL.md](SKILL.md) picks the mode and the agents.

## Modes

| Mode | Use it when | You get |
|---|---|---|
| **New game** | You have an idea, a reference image or a genre | A small playable loop and the right pipeline for its art |
| **Improve a game** | A build exists and something looks or runs wrong | Playtest and review findings before any art is redone |
| **One asset** | You need a sprite, sheet, tileset, effect, shader or model | The finished file, ready to import |

## Agents

| Agent | Use it for |
|---|---|
| [game-director](agents/game-director.md) | Triage, mode choice, routing to the other agents |
| [pixel-2d-pipeline](agents/pixel-2d-pipeline.md) | The pixel art pipeline from end to end, from brief to engine import |
| [pixel-character-creature-forge](agents/pixel-character-creature-forge.md) | Characters, creatures, LPC bodies, sprite sheets and 2D rigs |
| [pixel-cleanup-normals-pipeline](agents/pixel-cleanup-normals-pipeline.md) | Grid snapping, palette lock, background removal, normals, UV skins |
| [vfx-shaders-juice-specialist](agents/vfx-shaders-juice-specialist.md) | Pixel VFX, post effects, CRT, LUT day and night, environment shaders |
| [asset-pipeline-3d](agents/asset-pipeline-3d.md) | The 3D pipeline from end to end, from brief to GLB in engine |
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

## What's inside

| Folder | Contents |
|---|---|
| `agents/` | Seventeen prompts for pipelines, genres and quality checks |
| `references/` | Guides for every tool, engine and design method |
| `scripts/` | Generators, converters, optimizers, catalog search and tests |
| `tools/` | Schemas, presets, shaders, scene templates and catalogs |

## References

| Topic | Guides |
|---|---|
| Pixel art | [generate2dsprite](references/generate2dsprite.md), [video2dsprite](references/video2dsprite.md), [opensprite](references/opensprite.md), [image-to-pixel](references/image-to-pixel.md), [pixel-snapper](references/pixel-snapper.md), [sprite-stacking](references/sprite-stacking.md), [pixel-perfect](references/pixel-perfect.md), [godot-pixel-pipeline](references/godot-pixel-pipeline.md), [sprite-shadows-2d](references/sprite-shadows-2d.md), [sprite-stacking-3d-rotation](references/sprite-stacking-3d-rotation.md), [mode-7-floor](references/mode-7-floor.md), [seam-carving-pixel-art](references/seam-carving-pixel-art.md), [playable-screenshots](references/playable-screenshots.md), [ply2d](references/ply2d.md), [pixel-forge](references/pixel-forge.md), [pixel-barista](references/pixel-barista.md), [aseprite-mcp](references/aseprite-mcp.md), [isometric-pixel-scale](references/isometric-pixel-scale.md), [paper-doll-clothing](references/paper-doll-clothing.md), [seated-characters-and-furniture](references/seated-characters-and-furniture.md) |
| Effects | [vfx-forge](references/vfx-forge.md), [pixelfx](references/pixelfx.md), [pixel-art-fire-and-waterfall](references/pixel-art-fire-and-waterfall.md), [slashfx](references/slashfx.md), [effekseer](references/effekseer.md), [tsubunova](references/tsubunova.md), [vfxsmith](references/vfxsmith.md), [crt-shader](references/crt-shader.md), [pixel-postfx](references/pixel-postfx.md), [color-cycled-lava](references/color-cycled-lava.md), [additive-blending-2d](references/additive-blending-2d.md), [radiance-cascades-2d](references/radiance-cascades-2d.md) |
| 3D | [blender-kiln](references/blender-kiln.md), [render-compare](references/render-compare.md), [dotta-experiments](references/dotta-experiments.md), [triposr](references/triposr.md), [unirig](references/unirig.md), [material-maker](references/material-maker.md), [asset-harmonizer](references/asset-harmonizer.md), [glb-forge](references/glb-forge.md), [anime-3d-look](references/anime-3d-look.md), [believable-3d-details](references/believable-3d-details.md), [mapsynth](references/mapsynth.md), [local-image-to-3d](references/local-image-to-3d.md), [staged-blender-worlds](references/staged-blender-worlds.md) |
| Find assets | [asset-sources](references/asset-sources.md), [opengame-databases](references/opengame-databases.md), [simready-assets](references/simready-assets.md), [pixel-grove](references/pixel-grove.md), [opengamekit](references/opengamekit.md), [pixel-asset-manager](references/pixel-asset-manager.md), [lpc-character-generator](references/lpc-character-generator.md), [game-assets-mcp](references/game-assets-mcp.md) |
| Design and testing | [fantasy-first-design](references/fantasy-first-design.md), [pixelquest-studio](references/pixelquest-studio.md), [susuki](references/susuki.md), [game-engineering](references/game-engineering.md), [playtest](references/playtest.md), [playtest-before-players](references/playtest-before-players.md), [game-build-audit](references/game-build-audit.md), [player-guidance](references/player-guidance.md), [loot-fairness](references/loot-fairness.md), [coop-rejoin](references/coop-rejoin.md), [gamedev-craft](references/gamedev-craft.md), [sakurai-design-review](references/sakurai-design-review.md), [game-number-design](references/game-number-design.md), [game-economy-model](references/game-economy-model.md), [ink-stories](references/ink-stories.md) |
| Engines, tools and sound | [game-tool-stack](references/game-tool-stack.md), [unity-mcp](references/unity-mcp.md), [visual-novel-engines](references/visual-novel-engines.md), [sound-and-voice-generators](references/sound-and-voice-generators.md), [unreal-mcp](references/unreal-mcp.md), [comfyui](references/comfyui.md) |

These are the main guides. [SKILL.md](SKILL.md) lists all of them in pipeline order.

## Local libraries and assets

Large third-party code and data stay on disk and out of git:

| Folder | Contents | Where the links are |
|---|---|---|
| `libraries/` | 44 cloned upstream projects and three skill collections (`blender-skills`, `awesome-gamedev`, `claude-code-game-studios`) | [tools/third-party-notices.md](tools/third-party-notices.md) |
| `assets/` | 3D model packs, pixel art datasets, LPC parts | [references/asset-sources.md](references/asset-sources.md) |
| `.polyspoon/` | Local Polyspoon model projects | [references/polyspoon.md](references/polyspoon.md) |
| `projects/` | Your own local game projects | None, never pushed |
| `node_modules/` | Node packages from `package.json` | `npm install` |

## Scripts

Scripts write to `out/` in the folder you run them from. Every generator has `--help`.

```bash
python scripts/asset_search.py --help
python scripts/vfx_forge.py presets
python scripts/normal_map_gen.py --help

# toolkit checks
python scripts/validate_toolkit.py --root .
python scripts/test_toolkit.py
```

## Requirements

- Python 3.10 or newer. Most scripts need only Pillow and NumPy.
- Blender for `blender_kiln.py` and the Blender stages of the harmonizer.
- OpenCV (`opencv-python`) for `render_compare.py`.
- Node.js for `glb_forge.py` and the 67js modules.
- PyTorch for image-to-3D and AI retexturing.

Each guide names what it needs.

## Limits

- Large libraries and asset packs are not in this repository. The table above shows where to get them, and guides that use them need the download first.
- Generated art needs a human look. Checks find off-grid pixels and broken files, not weak design.
- Every asset has its own license. Check it before you ship.

## Related toolkits

- [game-experience-engineering-toolkit](https://github.com/mulosbron/game-experience-engineering-toolkit): game feel, visuals, animation, audio and performance
- [procedural-world-engineering-toolkit](https://github.com/mulosbron/procedural-world-engineering-toolkit): world generation, maps, tiles and levels
- [design-engineering-toolkit](https://github.com/mulosbron/design-engineering-toolkit): UI, UX, design systems and motion

## Credits

Several pixel art techniques come from the excellent guides on the [SpriteCook blog](https://www.spritecook.ai/blog). Each one is linked from its reference and listed in [third-party-notices.md](tools/third-party-notices.md#spritecook-guides).

Third-party projects keep their own licenses. See [third-party-notices.md](tools/third-party-notices.md) and [asset-sources.md](references/asset-sources.md).
