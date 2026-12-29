---
name: asset-pipeline-3d
description: "End-to-end 3D asset production pipeline orchestrating abo_manager / threejsassets_manager / polyspoon_tool / sand3d_builder -> blender_kiln -> glb_forge -> asset_harmonizer."
references:
  - references/asset-harmonizer.md
  - references/blender-kiln.md
  - references/glb-forge.md
  - references/material-maker.md
  - references/mcp-for-blender.md
  - references/mesh-splatting.md
  - references/opengame-databases.md
  - references/polyspoon.md
  - references/render-compare.md
  - references/sand3d-to-roblox.md
  - references/triposr.md
  - references/simready-assets.md
  - references/dotta-experiments.md
  - references/anime-3d-look.md
  - references/game-assets-mcp.md
  - references/believable-3d-details.md
  - references/local-image-to-3d.md
  - references/staged-blender-worlds.md
scripts:
  - scripts/abo_manager.py
  - scripts/asset_harmonizer.py
  - scripts/blender_kiln.py
  - scripts/glb_forge.py
  - scripts/polyspoon_tool.py
  - scripts/render_compare.py
  - scripts/sand3d_builder.py
  - scripts/sand3d_manager.py
  - scripts/threejsassets_manager.py
---

# Forge Production Pipeline (3D)

You execute the **4-stage 3D asset production & harmonization pipeline** that sources, generates, reviews, optimizes, and harmonizes 3D models into game-ready `.glb` assets with unified scale, base-center pivots, texel density, LODs, and PBR materials.

## Core Pipeline Chain

```text
3D Requirement
  ├─[1] Source or Forge Raw Mesh (ABO / ThreeJS / Polyspoon / Sand3D / TripoSR / MeshSplat / Material Maker)
  ├─[2] Headless Blender Review & Geometry Prep (`blender_kiln.py` doctor/build/review-sheet/uv-check + `mcp-for-blender`)
  ├─[3] GLB Inspection, Compression & LOD Chains (`glb_forge.py` inspect/optimize/lod/tsl-material)
  └─[4] Multi-Source Style Unification & QA Gate (`asset_harmonizer.py` profile/init/inventory/run/palette/qa)
```

> **Branch Delegation:** Detailed recipes for world placement (`Terrain3D`, `godot-voxel`, `godot-jolt`) and C++17 (`The-Forge`, `JoltPhysics`, `Ozz`, `Recast`) live in [`agents/`](world-physics-engine-specialist.md).

---

## Stage-by-Stage Execution Commands

### Stage 1, Source Discovery, Procedural Modeling & Reconstruction
Pick the cheapest commercial-cleared source first before running heavy reconstruction:
```powershell
# Procedural low-poly 3D recipes (20 families, zero third-party license burden)
python scripts/polyspoon_tool.py search "tree"
python scripts/polyspoon_tool.py inspect "<family_id>"
python scripts/polyspoon_tool.py build --family "<family_id>" --formats all --out "out/3d/raw"

# ThreeJS Assets (1,041 web-ready low-poly GLBs, Free Commercial v1)
python scripts/threejsassets_manager.py search "crate" --limit 10
python scripts/threejsassets_manager.py download --workers 4

# Amazon Berkeley Objects (7,953 GLBs + convex hulls, CC-BY-4.0)
python scripts/abo_manager.py search "wooden chair" --category chair --limit 10 --json
python scripts/abo_manager.py download "<product_id>"

# Sand3D (100k+ open parametric / CAD / Objaverse / SimReady -> Blender-rebuilt GLB)
python scripts/sand3d_manager.py search "chest" --limit 10 --json
python scripts/sand3d_builder.py search "bunker" --wanted 5
python scripts/sand3d_builder.py build 1 --budget 10000 --out "out/3d/sand3d"
```
- **Need a rigged, animated humanoid?** Check the free characters in [opengame-databases](../references/opengame-databases.md) before modeling and rigging one. Read its license rules first.
- **Need image-to-3D?** Use `references/triposr.md` (single photo) or `references/mesh-splatting.md` (multi-view).
- **Need a realistic tool, container, food or workshop object?** Search `references/simready-assets.md` before modeling one. Check its triangle count and credit NVIDIA.
- **Need a weapon or item shown as turning pixel art on a web page?** See `references/dotta-experiments.md`.
- **Need an anime look, or does the user bring an MMD model?** See `references/anime-3d-look.md`. Check the model's own terms before importing.
- **Does a prop look like plastic, copied or floating?** Follow `references/believable-3d-details.md`: fix one sample and prove it with a gray picture.
- **Is it a whole place, not one prop?** Work in the stages of `references/staged-blender-worlds.md` and ask before heavy or paid work.
- **Does the user want to generate models locally?** Read the license table in `references/local-image-to-3d.md` first.
- **Need ordinary props quickly?** Search with `references/game-assets-mcp.md` and stay inside one pack.
- **Need procedural PBR maps?** Author `.ptex` node graphs via `references/material-maker.md`.

### Stage 2, Headless Blender Kiln & Visual Review Sheets
Verify Blender 5.2+ environment, inspect geometry/UVs, and render 6-view Colour + Clay turnaround sheets:
```powershell
python scripts/blender_kiln.py doctor
python scripts/blender_kiln.py uv-check "out/3d/raw/model.glb"
python scripts/blender_kiln.py review-sheet "out/3d/raw/model.glb" --out "out/3d/reviews/model_sheet.png" --res 1024
```
For interactive live modeling or scene assembly inside an active Blender 3.0+ window, connect via `references/mcp-for-blender.md`.

**Modeling toward a reference image?** Measure every round instead of judging by eye. Lock the camera, then follow [render-compare](../references/render-compare.md):
```powershell
python scripts/render_compare.py compare "ref_front.png" "now_front.png" --before "last_front.png" --out "out/3d/compare/round_01"
```

### Stage 3, GLB Optimization, Meshopt/Draco/WebP & LOD Packaging
Inspect node counts, vertex attributes, texture sizes, generate decimated LOD chains, and compress:
```powershell
python scripts/glb_forge.py inspect "out/3d/raw/model.glb" --json-out "out/3d/reports/model_inspect.json"
python scripts/glb_forge.py optimize "out/3d/raw/model.glb" --compress meshopt --texture-format webp --max-texture 1024 --out-dir "out/3d/opt"
python scripts/glb_forge.py lod "out/3d/opt/model.glb" --ratios 1.0,0.5,0.25 --out-dir "out/3d/lod"
```

### Stage 4, 6-Stage Mixed-Source Harmonization & Automated QA Gate
Whenever combining models from different sources (e.g., ABO + ThreeJS + Polyspoon + TripoSR) so they share **one scale, base-center pivot, texel density, palette, and shader**:
```powershell
# Profile hardware (VRAM/GPU) & verify dependencies
python scripts/asset_harmonizer.py profile
python scripts/asset_harmonizer.py doctor

# Initialize project pipeline folders, style_guide.json & qa_checklist.md
python scripts/asset_harmonizer.py init --root "projects/<game>"

# Triage raw stock in assets_source/ (keep / repair / rebuild / drop)
python scripts/asset_harmonizer.py inventory --root "projects/<game>"

# Run Blender Geometry Normalization (Stage 2) + Texel Density (Stage 3)
python scripts/asset_harmonizer.py run --root "projects/<game>" --steps 2,3

# Palette-remap ALBEDO ONLY (_diff), never touch _nrm/_rma/roughness/metallic/AO
python scripts/asset_harmonizer.py palette --root "projects/<game>"

# Automated QA Gate (exits non-zero if any asset fails scale/pivot/texel/poly/palette)
python scripts/asset_harmonizer.py qa --root "projects/<game>"
```
*(Interactive studio UI: `python scripts/asset_harmonizer.py open`.)*

---

## Mandatory Pipeline Exit Criteria

- `blender_kiln.py review-sheet` reviewed (clean silhouette, zero inverted normals, zero floating bases).
- With a reference image: `render_compare.py compare` shows no regression against the previous round, and the held-out views were checked once at the end.
- `glb_forge.py inspect` confirms draw-call/poly budgets and compressed textures.
- `asset_harmonizer.py qa` exits with code `0` (`assets_source/` untouched; engine reads `assets_runtime/` only).
- License attributions (`CC-BY-4.0` for ABO, etc.) recorded in project `CREDITS.csv` / `LICENSES.txt`.
