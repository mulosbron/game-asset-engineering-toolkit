# NVIDIA SimReady: Realistic 3D Objects with Physics Data

[NVIDIA SimReady Assets](https://huggingface.co/datasets/nvidia/simready-assets) is a free library of 3,285 realistic objects in USD, about 506 GB on 2026-12-29. It has food, kitchenware, boxes, hand tools, pallets, medical devices, engine parts and vehicle parts, with real sizes, mass and joints. License: CC BY 4.0.

Checked by reading the dataset cards, file lists and catalogs. No model was downloaded or imported for this page.

## Start with the GLB copy, not the original

The originals are made for simulators. One electric kettle folder is about 1 GB and one torque wrench about 210 MB. A community project, [codepawl/simready-glb](https://huggingface.co/datasets/codepawl/simready-glb), converted 2,595 of them to GLB:

| Folder | Use for | Typical file |
|---|---|---|
| `engine/<asset>/<asset>.glb` | Godot, Unreal, Blender | 1.2 MB, JPEG textures, no special compression |
| `glb/<asset>.glb` | three.js, Babylon.js | 0.4 MB, needs the meshopt decoder |
| `mobile/<asset>/<asset>.glb` | Phones | 0.2 MB, a quarter of the triangles, needs meshopt and KTX2 |
| `lods/<asset>/` | Distant copies | Three simpler levels |

Its author reports importing samples into Unreal 5.8 and Godot 4.7.2, and did not test Unity. About 860 of NVIDIA's current objects are not in this copy. Take the USD original only for those, and only after telling the user its size.

## When to use it

- **Good:** realistic kitchens, workshops, warehouses, clinics and garages; doors and drawers that open; objects with a believable weight.
- **Bad:** stylized or low poly games, characters, buildings, nature. One realistic wrench among flat-shaded props looks wrong.

For other styles see [asset-sources](asset-sources.md). `scripts/sand3d_manager.py` also has a `simready` set. That is a **different** dataset, by Sandflow, with programs that rebuild objects in Blender.

## Search without downloading the library

The catalog is about 1 MB. Print the matches only and never load the file into context:

```python
import json, sys, urllib.request
BASE = "https://huggingface.co/datasets/codepawl/simready-glb/resolve/main/"
words = [w.lower() for w in sys.argv[1:]]
with urllib.request.urlopen(BASE + "metadata.jsonl", timeout=60) as r:
    rows = [json.loads(line) for line in r if line.strip()]
hits = [x for x in rows if all(w in (x["asset"] + " " + x["category"]).lower() for w in words)]
for x in sorted(hits, key=lambda x: x["triangles"])[:15]:
    print(x["asset"], x["category"], x["triangles"], "triangles", x["draw_calls"], "draws", x["joints"], "joints")
```

Search with plain English nouns such as `wrench`, `cabinet` or `chair`. Names are written like `handTool_wrench_torque_a01`. Show the user the pictures from `thumbs/<asset>.webp` or the [3D viewer](https://huggingface.co/spaces/codepawl/simready-glb-viewer) before choosing.

## Bring it into a game

1. Write a short list of objects the scene needs, with a triangle budget for each.
2. After the user agrees to the list and size, download single files:

   ```sh
   hf download codepawl/simready-glb --repo-type dataset --include "engine/handTool_wrench_torque_a01/*" --local-dir ./simready
   ```

3. **Check the budget.** Half of the models have over 28,000 triangles, about 1,060 have over 50,000 and one has 5.5 million. That is too much for a small prop. Reduce it with [glb-forge](glb-forge.md) and make LODs.
4. **Join draw calls.** One object in ten needs 18 or more. Merge parts that never move.
5. **Set up physics yourself.** Godot and Unreal do not read the physics extension in these files. Mass (kg), joint pivots, axes and limits are also stored as node extras, so read them in an import script. Use simple collision shapes for props.
6. Match materials and light to the game with [asset-harmonizer](asset-harmonizer.md), and compare a render with [render-compare](render-compare.md).
7. Keep one shared folder of downloaded models with their names, so nothing is fetched twice.

## License

CC BY 4.0 allows commercial use, but credit is **required**. Put this in the credits and in the asset list, for the original or the GLB copy:

> "[asset name]" by NVIDIA, from SimReady Assets (huggingface.co/datasets/nvidia/simready-assets), CC BY 4.0. Changes: converted to GLB, simplified.

The converter's work deserves a link too. The rule covers this dataset only: other datasets with "SimReady" in the name use other licenses, some of them non-commercial. Check for real logos and labels on an object before shipping it.

## Check

- Size in meters is right next to a 1.8 m character.
- Triangles, draw calls and texture size fit the budget.
- Doors and drawers turn around the right edge and stop at their limits.
- The credits name NVIDIA, the license and the changes.
