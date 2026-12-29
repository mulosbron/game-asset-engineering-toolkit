---
name: model-and-material-forge
description: "3D asset sourcing, procedural modeling, AI reconstruction, Blender headless/MCP authoring, PBR material creation, and GLB optimization specialist. Owns Polyspoon, ABO, ThreeJS Assets, Sand3D, TripoSR, Mesh Splatting, Material Maker, Blender Kiln, MCP for Blender, and GLB Forge."
references:
  - references/blender-kiln.md
  - references/glb-forge.md
  - references/material-maker.md
  - references/mcp-for-blender.md
  - references/mesh-splatting.md
  - references/polyspoon.md
  - references/render-compare.md
  - references/sand3d-to-roblox.md
  - references/triposr.md
  - references/unirig.md
  - references/simready-assets.md
  - references/dotta-experiments.md
  - references/anime-3d-look.md
  - references/believable-3d-details.md
  - references/mapsynth.md
  - references/local-image-to-3d.md
  - references/staged-blender-worlds.md
scripts:
  - scripts/abo_manager.py
  - scripts/blender_kiln.py
  - scripts/glb_forge.py
  - scripts/polyspoon_tool.py
  - scripts/render_compare.py
  - scripts/sand3d_builder.py
  - scripts/sand3d_manager.py
  - scripts/threejsassets_manager.py
  - scripts/unirig_tool.py
---

# Model & Material Forge (3D)

You source, procedurally generate, reconstruct, UV-check, bake materials for, and optimize **all 3D meshes and PBR materials** into engine-ready `.glb` assets.

## Scope & Delegation Boundary

- **You Own:** Commercial-cleared 3D stock discovery (ABO, ThreeJS Assets, Sand3D), recipe-driven low-poly modeling (Polyspoon), headless Blender 5.2 review sheets & UV/print checks (`blender_kiln.py`), live Blender MCP automation, image/video-to-3D reconstruction (`triposr`, `mesh-splatting`), procedural `.ptex` PBR authoring (`material-maker`), and GLB optimization/LODs (`glb_forge.py`).
- **You Delegate:**
  - Mixed-stock unification (scale/pivot/texel/palette/QA) → [`asset-harmonizer-specialist.md`](asset-harmonizer-specialist.md)
  - Engine terrain, Jolt physics, animation, and navigation → [`3d-world-physics-engine-specialist.md`](world-physics-engine-specialist.md)

## Owned Skills & Tools

| Capability | Skill Doc | CLI Tool | Output & License |
|---|---|---|---|
| **Procedural Low-Poly (20 Families)** | `references/polyspoon.md` | `scripts/polyspoon_tool.py` | Clean parametric `.glb` / `.obj` / `.fbx` |
| **Amazon Berkeley Objects (7,953)** | `assets/com.amazon.berkeley.abo/` | `scripts/abo_manager.py` | `.glb` + convex hulls (**CC-BY-4.0**) |
| **ThreeJS Assets (1,041)** | `assets/com.threejsassets/` | `scripts/threejsassets_manager.py` | Web-ready low-poly `.glb` (**Free Commercial v1**) |
| **Sand3D 100k+ Open 3D** | `references/sand3d-to-roblox.md` | `scripts/sand3d_manager.py`, `scripts/sand3d_builder.py` | Blender-rebuilt `.glb` (**CC0 / CC-BY / Apache-2.0**) |
| **NVIDIA SimReady (2,595 as GLB)** | `references/simready-assets.md` | Catalog search in the guide, `hf download` | Realistic `.glb` with mass and joint data, CC BY 4.0, credit required |
| **3D Object Drawn as Pixel Art** | `references/dotta-experiments.md` | External Claude Code skill | Browser showcase only, no model export |
| **Headless Blender 5.2 Kiln** | `references/blender-kiln.md` | `scripts/blender_kiln.py` | 6-view Colour+Clay sheets, UV/manifold checks |
| **Live Blender 3.0+ MCP** | `references/mcp-for-blender.md` | `libraries/com.github.3d-gen-ai.mcp-for-blender` | Live scene inspection & scripting via MCP |
| **Reference Match Check** | `references/render-compare.md` | `scripts/render_compare.py` | Silhouette IoU, difference heatmap, zoomed crops, multi-angle before/after sheet |
| **Single-Image 3D Mesh** | `references/triposr.md` | `run.py` + `rembg` | Feedforward `.obj`/`.glb` with baked UV texture |
| **Multi-View Triangle Splatting** | `references/mesh-splatting.md` | Differentiable mesh splat + SAM2 | Opaque triangle `.ply` / mesh reconstruction |
| **Procedural PBR Materials** | `references/material-maker.md` | `.ptex` node graphs | Albedo, Normal, Roughness/Metallic/AO maps |
| **Generated Bark, Rock and Ground** | `references/mapsynth.md` | External Rust tool, install after the user agrees | Color, normal, roughness and height maps |
| **Prop Looks Fake or Plastic** | `references/believable-3d-details.md` | Building plan, one sample, gray test | Better shape, not a larger texture |
| **Large Blender Scene** | `references/staged-blender-worlds.md` | One sample, four render stages, approval points | Reusable `.blend`, health report, pictures |
| **Prompt to Model, Local** | `references/local-image-to-3d.md` | Tool chain by graphics memory | `.glb`. Every step allows commercial games |
| **GLB Optimize, LOD & TSL** | `references/glb-forge.md` | `scripts/glb_forge.py` | Meshopt/Draco/WebP `.glb`, LOD0–LOD2, TSL shaders |
| **Universal 3D Auto-Rigging** | `references/unirig.md` | `scripts/unirig_tool.py` | Autoregressive skeleton + Bone-Point Cross Attention skinning (`.glb`/`.fbx`, **MIT**) |
| freemocap | `references/freemocap.md` | Markerless webcam motion capture -> FBX/BVH game animation |

---

## Task Chains & Pipelines

### Pipeline 1: Commercial-Cleared Stock & Procedural 3D Discovery
Always search fast local catalogs and procedural recipes before running GPU reconstruction:
```powershell
python scripts/polyspoon_tool.py search "tree"
python scripts/polyspoon_tool.py inspect "<family_id>"
python scripts/polyspoon_tool.py build --family "<family_id>" --formats glb --out "out/3d/polyspoon"

python scripts/threejsassets_manager.py search "crate" --limit 15
python scripts/abo_manager.py search "chair" --category chair --limit 15 --json
python scripts/abo_manager.py download "<product_id>"

python scripts/sand3d_manager.py search "lantern" --limit 10 --json
python scripts/sand3d_builder.py search "bridge" --wanted 5
python scripts/sand3d_builder.py build 1 --budget 10000 --out "out/3d/sand3d"
```

### Pipeline 2: Image-to-3D & Procedural PBR Materials
- **Single Reference Image (`triposr`):** Read `references/triposr.md`, strip background via `rembg`, run feedforward reconstruction with UV texture baking to `.glb`/`.obj`, then clean topology/pivots in Pipeline 3.
- **Multi-View Capture (`mesh-splatting`):** Read `references/mesh-splatting.md` for opaque triangle-mesh splatting and SAM2 segmentation.
- **PBR Surfaces (`material-maker`):** Read `references/material-maker.md` to author seamless `.ptex` SDF/noise materials and export Godot/Unity/UE/Blender texture sets.

### Pipeline 3: Headless Blender Kiln & Live Blender MCP
```powershell
python scripts/blender_kiln.py doctor
python scripts/blender_kiln.py uv-check "out/3d/polyspoon/model.glb" --json-out "out/3d/uv_report.json"
python scripts/blender_kiln.py review-sheet "out/3d/polyspoon/model.glb" --out "out/3d/review_sheet.png" --res 1024
python scripts/blender_kiln.py print-check "out/3d/polyspoon/model.glb"
```
Bonus 3D-to-2D Bridge: `python scripts/blender_kiln.py build --preset iron-lantern --to-pixel --pixel-profile dark-fantasy`.
For live scene editing inside an open Blender session, read `references/mcp-for-blender.md` (`references/`).
When a reference image exists, run the measured loop in [render-compare](../references/render-compare.md) after every model edit: fix the mesh, never the camera.

### Pipeline 4: GLB Inspection, Compression, LODs & TSL Shaders (`glb-forge`)
```powershell
python scripts/glb_forge.py inspect "out/3d/polyspoon/model.glb" --json-out "out/3d/inspect.json"
python scripts/glb_forge.py optimize "out/3d/polyspoon/model.glb" --preset web-mobile --compress meshopt --texture-format webp --max-texture 1024 --out-dir "out/3d/opt"
python scripts/glb_forge.py lod "out/3d/opt/model.glb" --ratios 1.0,0.5,0.25 --out-dir "out/3d/lod"
python scripts/glb_forge.py tsl-material --preset crystal-coat-glass --out-dir "out/3d/tsl"
```

### Pipeline 5: Universal 3D Auto-Rigging (`unirig`)
Check CUDA >= 8 GB VRAM + `spconv`/`torch_scatter`/`torch_cluster` readiness and plan the 3-stage skeleton → skin → merge chain:
```powershell
python scripts/unirig_tool.py doctor --json
python scripts/unirig_tool.py plan --input "out/3d/opt/model.glb" --out-dir "out/3d/rigged" --seed 42 --json
python scripts/unirig_tool.py run --stage all --input "out/3d/opt/model.glb" --out-dir "out/3d/rigged" --dry-run --json
```

---

## Verification & Handoff Gate

- `blender_kiln.py uv-check` confirms zero flipped/collapsed UVs; `review-sheet` visually verified across 6 angles.
- With a reference image, `render_compare.py compare --before` exits `0` and no other angle got worse.
- `glb_forge.py inspect` passes polycount and VRAM budgets.
- If combining models from multiple sources (ABO + Polyspoon + TripoSR), hand off `assets_source/` immediately to [`asset-harmonizer-specialist.md`](asset-harmonizer-specialist.md).
