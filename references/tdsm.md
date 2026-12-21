# Top Down Sprite Maker (`tdsm`)

Desktop pixel-art character sprite sheet creator (`libraries/com.github.jbunke.tdsm`, Java source + desktop binaries on Steam/itch.io).

> **Not published with this package.** TDSM ships under an end-user license that forbids distributing copies, so `libraries/com.github.jbunke.tdsm/` is kept local only. If it is missing, install TDSM from its official Steam or itch.io page, or clone [jbunke/tdsm](https://github.com/jbunke/tdsm) for personal use.

---

## Core Capabilities

1. **Controlled Randomization with Layer Locks:** Lock any customization layers you want to keep fixed (e.g., hair, skin tone, weapon, outfit) and randomize only the remaining unlocked layers to rapidly generate NPC/party variations.
2. **Smart Dependent Layering:** Dependent layers automatically adapt when parent layers change (for example, changing body type updates clothing to fit while preserving the chosen outfit).
3. **External ZIP Sprite Styles:** Art styles are loaded separately as `.zip` packs (free and paid styles on itch.io; custom styles authorable via `jbunke/tdsm-api`). Each style defines its own animations, layers, customization options, and frame dimensions.
4. **Configurable Sheet Layout & Sizing:**
   - **Sizing:** Crop or pad frames from `1×1 px` up to `128×128 px`.
   - **Sequencing:** Pick which directions and animations to export and set their exact order.
   - **Axis Layout:** Control how directions and distinct animations are arranged along rows/columns.
5. **Exports & Reloadable JSON:**
   - Transparent **PNG sprite sheet**
   - **JSON metadata** (stores layer selections & sheet layout; can be re-uploaded into TDSM to reload and edit the exact character whenever its source ZIP style is loaded)
   - **Stipple Effect** project with each customization layer separated onto its own editable layer

---

## Engine Handoff Pipeline (`game-asset-engineering-toolkit`)

After exporting a PNG sprite sheet + JSON from TDSM:

```powershell
# Slice TDSM sheet into GameMaker/Godot horizontal animation strips (*_stripN.png)
python scripts/sprite_slicer.py slice "path/to/tdsm_sheet.png" --width 32 --height 32 --gamemaker-strip --out "out/tdsm_strips"

# Generate 2D dynamic lighting normal maps (*_n.png) after final strip layout
python scripts/normal_map_gen.py "out/tdsm_strips" --out "out/tdsm_normals"
```

- Always keep **Bottom-Center** pivot / feet origin for top-down Y-sorting (`y_sort_enabled` in Godot 4, `depth = -bbox_bottom;` in GameMaker).
- Keep the exported `.json` alongside the `.png` in your project's `art_src/` folder so characters can be reloaded into TDSM later for outfit/palette revisions.

---

## License & Provenance (EULA, Read Before Use)

TDSM is distributed under its [EULA](https://github.com/jbunke/tdsm) (not MIT/CC0):
- **Allowed:** Personal or commercial game projects; private cloning/modification of source code; distributing or selling original custom TDSM sprite styles.
- **Prohibited:** Redistributing or selling copies of TDSM itself; NFT/crypto projects; training generative AI models with TDSM.
- **Style IP Note:** Some community/third-party ZIP styles may depict existing IPs, verify each style's license before commercial release.
