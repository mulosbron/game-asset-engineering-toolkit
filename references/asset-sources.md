# Asset Sources

Large binary assets (meshes, textures, sprite datasets) live in the git-ignored `assets/` folder so they are downloaded once and kept locally. This file records where each collection came from and how to rebuild it. Searchable offline catalogs are tracked in `tools/` (`tools/abo_catalog.json`, `tools/threejsassets_catalog.json`, `tools/lpc_catalog.json`, `tools/pixel_art_atlas_index.json` and friends).

| Local folder | Source | License | Rebuild |
|---|---|---|---|
| `assets/com.amazon.berkeley.abo` | <https://amazon-berkeley-objects.s3.amazonaws.com/index.html>, mirror <https://huggingface.co/datasets/codepawl/abo-glb> | CC-BY-4.0 | `python scripts/abo_manager.py download --limit 50` |
| `assets/com.threejsassets` | <https://threejsassets.com/> | Free Commercial Asset License v1, no redistribution of raw files | `python scripts/threejsassets_manager.py download --limit 50` |
| `assets/co.huggingface.sandflow.sand3d` | <https://huggingface.co/datasets/Sandflow/sand3d-objaverse>, `sand3d-simready`, `sand3d-cad`, `sand3d-articraft`, `sand3d-automate` | CC-BY-4.0, CC0 1.0, Apache 2.0 per item | `python scripts/sand3d_builder.py search "bunker" --wanted 5` |
| `assets/co.huggingface.angais.pixel-art-atlas-1.4m` | <https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m> | CC0 1.0 | `python scripts/pixel_atlas_manager.py --help` |
| `assets/com.github.sparklinlabs.superpowers-asset-packs` | <https://github.com/sparklinlabs/superpowers-asset-packs> | CC0 1.0 | `git clone` the upstream repository |
| `assets/org.opengameart.lpc` | <https://opengameart.org/content/lpc-collection>, <https://github.com/ElizaWy/LPC>, <https://github.com/universal-lpc-spritesheet-character-generator/universal-lpc-spritesheet-character-generator> | CC-BY-SA 3.0, GPL 3.0, dual licensed per part | `python scripts/lpc_character_builder.py --help` |
| `assets/loot-window` | Unknown, placeholder art | Do not ship | Draw or generate your own at the sizes in [loot-window](loot-window.md) |

Online sources that are searched live and have no local copy are in [opengame-databases](opengame-databases.md). Ready-made 3D effect sheets are in [tsubunova](tsubunova.md), realistic objects with physics data in [simready-assets](simready-assets.md), CC0 animated pixel sprites in [pixel-grove](pixel-grove.md) and preset effects, sounds and tiles in [opengamekit](opengamekit.md). To search many free sources at once and record every license, see [game-assets-mcp](game-assets-mcp.md).

Each asset folder keeps its own `LICENSES.txt` or `LICENSE` file next to the data. Keep that file with any asset you copy into a game, and check `git check-ignore -- <path>` before publishing.

Third-party code libraries in `libraries/` are listed with their upstream URLs and commits in [third-party notices](../tools/third-party-notices.md).
