# Staged Blender Worlds: Large Scenes with Approval Steps

Use this for a whole Blender place that will be used again: a street, a palace, a valley, for a trailer, background pictures or a game kit. It adds a work order around our Blender guides: test cheaply, ask before expensive work, measure after each stage.

Based on [3DWorldBuilding.skill](https://github.com/Newzil-git/3DWorldBuilding.skill) by Newzil (MIT), which was adapted, with permission, from a public article by 数字生命卡兹克. Written in our own words. Its text and script were read on 2026-12-29. The skill was not installed and its script was not run.

For one prop use [blender-kiln](blender-kiln.md). For scripting and live control use [mcp-for-blender](mcp-for-blender.md).

## Before modeling

1. Agree on what comes out: stills, video, or models for a game engine. Also the style, size, frame rate and whether the place is used again.
2. Check the Blender version, graphics card, free memory and free disk space.
3. Save a tiny scene, open it again and render it. This finds a broken setup before hours of work.
4. Write down the limits: triangles, texture size, time and money.

## One sample, then stages

Build a small part that shows the final quality, such as one house with its piece of street. Reuse parts through collections and instances.

| Stage | Renderer | Decide here | Do not judge yet |
|---|---|---|---|
| 1. Layout | Workbench, small picture | Size, paths, camera, timing | Materials and light |
| 2. Look | EEVEE | Materials, mood, fog | Exact reflections and glass |
| 3. Proof | The final renderer, on an easy, a medium and the heaviest frame plus a short clip | Noise, flicker, time per frame | |
| 4. Final | Same settings, locked | Nothing new | |

Fix a problem in the cheapest stage that shows it. For small details render only a crop, with camera, light and size unchanged.

**For a game,** stages 1 and 2 are usually enough in Blender. Do the proof **in the game engine**, because Cycles light and Blender node materials do not come along with a GLB. See [mcp-for-blender-level-design](mcp-for-blender-level-design.md) for player sizes and export.

## Ask the user before

- growing from the sample to the whole scene,
- changing the art direction,
- locking the final renderer and quality,
- a render that takes hours,
- anything paid, or sending project files to a render farm.

Give numbers with the question: measured seconds per frame x number of frames, disk space and price. Say which are measured and which are estimates. For unattended work, also agree on the longest time, the disk limit and the folders that may change, and stop when one is reached.

## Scene health report

The project has a small script that writes counts for a `.blend` file. We read it: it only reads scene data and writes the report file. Get it from the repository after the user agrees.

```sh
blender -b project.blend --python inspect_blender_scene.py -- --json --output reports/scene-v01.json
```

Compare the report with the last accepted version. From reading the code, know its limits:

- `polygons` counts each mesh **once**. A tree used 1,000 times counts as one tree, so the drawn total is higher.
- Modifiers such as Subdivision are not applied in the count.
- It counts simulations, but not whether they are baked.
- It does not measure memory, load time or render time. Record those yourself.

Next to the numbers, keep pictures from the same fixed cameras. [render-compare](render-compare.md) can measure the difference.

## Real or historical places

Mark every building as **documented** (with source), **concluded** (with reason) or **invented**. When sources disagree, show both and let the user choose. A realistic picture is not proof.

## Keep it reusable

- Save numbered versions of the `.blend` file. Never delete source files or accepted versions while cleaning up.
- Use relative paths and keep textures, linked files and caches together.
- Run one heavy job at a time: a build, a bake or a render.
- Write the state of each task to a file, so work can continue after a stop.

## Check

- The `.blend` file opens on its own, with no missing files.
- Each accepted stage has a report, pictures and the user's answer.
- Views away from the main camera hold up, if the place will be used again.
- Every fix is shown in a new render, not only described.
