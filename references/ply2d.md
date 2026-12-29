# ply2d: 3D Models as Rotating Pixel Sprites

[ply2d](https://github.com/danielwh2/ply2d) by Daniel White draws sprite stacks: flat slices on top of each other that look like a turning 3D object. MIT license, no dependencies, no WebGL.

Checked by reading its documentation on 2026-12-29. Not installed or run for this page. The project is young and changes quickly, so pin the version.

## Which sprite stacking tool

| Need | Use |
|---|---|
| Slices from four drawn views, or our engine code | [sprite-stacking](sprite-stacking.md), local |
| Turn a `.glb`, `.obj`, `.vox` or `.aseprite` file into slices | **ply2d** |
| Light, outlines, breaking apart or many turning objects on a web page | **ply2d** |
| A whole new game made of stacks | [susuki](susuki.md) |
| Free camera, perspective, bones or real reflections | A 3D engine |

## Convert a model

It needs Node.js 20 or later. Install after the user agrees.

```sh
npm i ply2d
npx ply2d convert car.glb -o out --resolution 36 --colors 32 --fill --sheet 16
npx ply2d inspect out/car.stack.json
```

You get a slice strip, a `.stack.json` file and, with `--sheet 16`, a sheet with 16 directions. **The sheet works in any engine without an adapter**, so try it first.

- The front is `+Z` for GLB and OBJ, and `-Y` for VOX.
- Version 0.1.1 imported models mirrored. Remove old corrections after an update.
- Aseprite tilemap layers are not accepted.

## Show it

- **Web:** `createSpriteStack` for one object, `SpriteStack` for React, and `ply2d/scene` for sorting, camera and exact clicks.
- **Godot 4, Phaser 3, Unity:** copy the adapter file from its repository and keep the MIT notice. The adapters have simpler shading than the web version.

## Speed

Drawing everything new each frame costs CPU time. By the author's numbers on a fast Mac, 100 cars take about 3.5 ms live and 0.3 ms from the cache of 72 angles. The cache has a fixed light and turns in steps of 5 degrees. Use it for crowds, and live drawing for the player.

## Good results

- Simple, chunky shapes with strong color areas. Thin mirrors and antennas vanish.
- Use the same resolution per meter for all objects.
- Move whole pixels, and sort by the point where the object touches the ground.
- For a drift, turn the body more than the direction of travel, and let smoke and tire marks follow the wheels.

## Check

- Front, back, left and right are correct, and text is not mirrored.
- Turn slowly once around: no flicker, no gaps between slices.
- Measure frame time with the real number of objects on a weak computer.
- The source model's license allows this use.
