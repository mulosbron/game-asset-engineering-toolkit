# Render Compare: Measured Visual Checks for 3D Modeling

Use this when you model toward a reference image and need to know whether an edit helped. Looking at a render and guessing burns rounds without moving the model. `scripts/render_compare.py` measures the gap locally and hands you one sheet to look at.

## When it fits

| Situation | Use |
|---|---|
| Front, side or back reference that the camera can match | `compare` every round, `sheet` for the other angles |
| One concept drawing with loose perspective | `compare` as a hint only. Drawn perspective is rarely consistent, so do not chase the score |
| No reference | `sheet` for before and after, plus your own review |

## Set up once

1. Fix camera position, focal length, resolution and lighting. Save them in the scene and never change them during the task.
2. Match the camera to the reference before touching the mesh. Orthographic references need an orthographic camera.
3. Render with a transparent background. A plain background also works, but a subject close to the background color loses parts of its mask.
4. Set aside two or three views with other angles or lighting. Do not look at them or tune for them until the final check.
5. Agree on a round limit, for example six.

## Each round

```bash
python scripts/render_compare.py compare ref_front.png now_front.png --before last_front.png --out out/3d/compare/round_03
python scripts/render_compare.py sheet --before last_front.png last_45.png last_side.png last_back.png --after now_front.png now_45.png now_side.png now_back.png --labels front 45 side back --out out/3d/compare/round_03/angles.png
```

1. Read `report.json` first, then open `diagnosis.png` and `angles.png`. Do not open the full-size renders one by one.
2. Name the largest region and its cause in the mesh, then make one focused change to the model.
3. Render the same angles again and compare with `--before`.
4. Keep the change only if the target region improved and no other angle got worse. Otherwise undo it.
5. Write one line per round: what changed, IoU before and after, kept or undone.

Stop when the held-out views look right, when the round limit is reached or when two rounds in a row bring no gain. Report what is still off.

## Reading the numbers

| Field | Meaning |
|---|---|
| `iou` | Silhouette overlap with the camera as rendered. 1.0 is a perfect match |
| `iou_fitted` | Overlap after matching height, base and center. Much higher than `iou` means framing or scale is off, not shape |
| `contour_mean_pct`, `contour_p95_pct` | Outline distance as a percentage of subject height. A high p95 with a low mean points to one local error |
| `iou_change` | Gain or loss since `--before` |
| `regions` | Strongest difference areas as `x, y, w, h`, also shown as zoomed crops |

In the overlay, red is missing from the render and blue is extra. `--min-iou` and `--max-drop` make the command exit with code 1, so a script can stop on a regression. There is no universal passing IoU: compare against the previous round.

## Rules

- Fix the mesh. Never move the camera, change the focal length, crop, or hide a bad area behind hair, props or shadow to raise the score.
- `--align fit` changes only the sheet, for references whose camera cannot be recovered. It hides scale errors, so check size separately.
- The heatmap also reacts to lighting and material differences. Compare in flat or clay shading when the question is about shape.

## What it cannot see

- Topology, inverted normals, UV faults and hidden intersections. Use `blender_kiln.py uv-check` and `review-sheet` from [blender-kiln](blender-kiln.md).
- Depth errors that keep the same outline. Compare depth passes as images, rendered with the same near and far range.
- Taste. A high IoU can still be a dull or wrong face, so a person makes the final call.

In a live session, take the renders through [mcp-for-blender](mcp-for-blender.md).

## Source

The idea of giving a modeling agent OpenCV as a ruler, with silhouettes, heatmaps, crops, multi-angle sheets and held-out views, comes from a post by [@JamesDa55049936](https://x.com/JamesDa55049936) about a practice among Japanese 3D creators. The post gives no measurements, so treat it as a working method and not a proven gain. The script here is original. Its tests are in `scripts/test_render_compare.py`.
