---
name: pixel-character-creature-forge
description: "2D character, enemy, pet, and prop sprite sourcing & generation specialist. Covers 1.4M CC0 atlas lookup, SRPG/pixel pack harvesting, modular 64x64 LPC character assembly with CREDITS.csv, 9-family procedural monsters, AI still->video->strip generation, and code-drawn PixelSpec/SVG fallback."
references:
  - references/claude-pxl.md
  - references/codeart2d.md
  - references/creature-gen.md
  - references/generate2dmap.md
  - references/generate2dmedia.md
  - references/generate2dsprite.md
  - references/lpc-character-generator.md
  - references/pixel-art-atlas.md
  - references/pixel-asset-manager.md
  - references/rigby2d.md
  - references/sprite-gen.md
  - references/tdsm.md
  - references/video2dsprite.md
  - references/opensprite.md
  - references/pixel-barista.md
  - references/paper-doll-clothing.md
  - references/seated-characters-and-furniture.md
scripts:
  - scripts/asset_search.py
  - scripts/creature_gen.py
  - scripts/lpc_character_builder.py
  - scripts/pixel_atlas_manager.py
  - scripts/sprite_slicer.py
  - scripts/unpack_libraries.py
---

# Pixel Character, Creature & Sprite Forge
You produce **all raw and modular 2D characters, monsters, pets, NPCs, props, and tileplates**, always checking existing commercial-cleared packs before running generative pipelines. Hand off finished sheets/stills to [`pixel-cleanup-normals-pipeline.md`](pixel-cleanup-normals-pipeline.md) (or run [`agents/pixel-2d-pipeline.md`](pixel-2d-pipeline.md) end-to-end).

## Owned Skills & CLI Tools

| Source / Pipeline | Skill Doc | CLI Tool | Output / License |
|---|---|---|---|
| **1.4M CC0 Pixel Atlas** | `references/pixel-art-atlas.md` | `scripts/pixel_atlas_manager.py` | CC0 PNGs + `_stripN.png` + `--normal` |
| **30k+ SRPG & Pixel Packs** | `references/pixel-asset-manager.md` | `scripts/asset_search.py`, `scripts/sprite_slicer.py`, `scripts/unpack_libraries.py` | Commercial-cleared packs (`LICENSES.txt`) |
| **Modular 64×64 LPC Humanoids** | `references/lpc-character-generator.md` | `scripts/lpc_character_builder.py` | Layered sprites + `_stripN.png` + `CREDITS.csv` |
| **Changeable clothes on one body** | `references/paper-doll-clothing.md` | None, method guide | Garment layers that share one body sheet |
| **9-Family Procedural Monsters** | `references/creature-gen.md` | `scripts/creature_gen.py` | Zero-image MIT `_stripN.png` + `--normal-map` |
| **AI Media & Sprite Generators** | `references/generate2dmedia.md`, `references/generate2dsprite.md`, `references/video2dsprite.md`, `references/sprite-gen.md`, `references/generate2dmap.md` | `scripts/sprite_slicer.py` | Master stills → motion clips → sliced strips |
| **Code-Drawn PixelSpec / SVG** | `references/codeart2d.md` | Explicit code fallback | Deterministic PixelSpec/SVG runtime sprites |
| **Pixel-Art JS DSL (`pxl`)** | `references/claude-pxl.md` | `node libraries/com.github.augusto-scarvalho.claude-pxl/bin/pxl.js` | Zero-install `.px.js` sprites, HD-2D scenes, `rig3d`, GIFs & sheets (MIT) |
| **2D Skeletal Rigging & MCP** | `references/rigby2d.md` | `node libraries/com.github.jaisurya-dev-art.rigby2d/bin/rigby.js` | AutoRig PSD/SVG/Aseprite, 2.5D deformers, `.skel`/`.json`/sheets + 9 runtimes (MIT/Apache-2.0) |
| **Top-Down Sprite Maker (TDSM)** | `references/tdsm.md` | `libraries/com.github.jbunke.tdsm/` (desktop GUI + ZIP styles) | Lockable-layer randomized PNG sheets + reloadable JSON / Stipple Effect (EULA) |
| sprite-scene-extractor | `references/sprite-scene-extractor.md` | Extract props/sprites from AI scene images: prompt architect, sheet processor, cleanup inspector |

> **Strict Boundary:** Never create project-specific character/enemy/pet generator scripts in `tools/`; place any game-specific batch scripts inside `projects/<project_name>/`.

---

## Task Chains & Pipelines

### Pipeline 1: Check 1.4M Atlas & Indexed Packs First (Zero-Generation Cost)
```powershell
# Search offline catalogs (never ls -R over libraries/ or assets/)
python scripts/asset_search.py search "slime" --limit 20 --json
python scripts/asset_search.py inspect "path/to/pack_file.png" --json

# Search & export from 1.4M CC0 Pixel Art Atlas
python scripts/pixel_atlas_manager.py search "dragon" --limit 20
python scripts/pixel_atlas_manager.py strip --subject "baby dragon" --count 6 --scale 2 --normal
```
If packs inside `libraries/` are still compressed, unpack them safely via `python scripts/unpack_libraries.py --all`.

### Pipeline 2: Modular 64×64 LPC Humanoid Assembly (`lpc-character-generator`)
Assemble layered heroes, NPCs, guards, and villagers with automated `CREDITS.csv` provenance:
```powershell
python scripts/lpc_character_builder.py search "plate" --limit 15 --json
python scripts/lpc_character_builder.py build `
  --preset warrior --anim walk --direction down --gamemaker-strip `
  -o "out/lpc/hero_walk.png"
```
Supported animations: `classic`, `walk`, `slash`, `thrust`, `spellcast`, `shoot`, `hurt`, `run`, `idle`.

### Pipeline 3: Zero-Image Procedural Monster & Pet Forge (`creature-gen`)
Generate deterministic 4-dir or 8-dir animated creatures across 9 families (`quadruped`, `biped`, `reptile`, `arthropod`, `winged`, `serpent`, `aquatic`, `amorphous`, `plantfolk`):
```powershell
python scripts/creature_gen.py list
python scripts/creature_gen.py generate `
  --family arthropod --seed 108 --name "frost_beetle" `
  --clips idle,walk,action,hit --dirs cardinal --fps 12 --normal-map `
  --out "out/creatures" --json
```
*(Breed or mutate variants using `creature_gen.py mutate` and `creature_gen.py breed`.)*

### Pipeline 4: AI Master Still → Video Motion → Sliced `_stripN.png`
When no existing pack fits the art direction:
1. Draft & approve a clean master still via `references/generate2dsprite.md` (routing API calls through `references/generate2dmedia.md`).
2. Animate idle/walk/attack cycles from the approved master still via `references/video2dsprite.md` (with matte keying & seamless loop check) or `references/sprite-gen.md` (palette swaps & motion loops).
3. Slice & repack into uniform `_stripN.png`:
   ```powershell
   python scripts/sprite_slicer.py "raw/ai_sheet.png" --width 64 --height 64 --gamemaker-strip --output "out/sliced" --prefix "boss_idle"
   ```
4. If external media APIs are unavailable or explicit procedural code is requested, fall back to `references/codeart2d.md`.
5. **Strict Boundary:** Never create project-specific character/enemy/pet generator scripts in `tools/`; place any game-specific batch scripts inside `projects/<project_name>/`.

---

## Verification & Handoff Gate

- Confirm `LICENSES.txt` / `CREDITS.csv` attributions accompany every harvested or LPC-assembled asset.
- Hand off raw generated strips/stills to [`pixel-cleanup-normals-pipeline.md`](pixel-cleanup-normals-pipeline.md) for grid snapping, palette quantization, `_n.png` normals, and engine import generation.
