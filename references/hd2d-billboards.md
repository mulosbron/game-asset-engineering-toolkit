# HD-2D Billboards: Standing Sprites on a Tilted 3D Ground

Use this to give a flat top-down pixel art game the HD-2D look with a real 3D camera: flat ground, sprites that stand up and face the camera, and shadows in the shape of each sprite.

> Credit: the method and the tested values come from SpriteCook's guide [HD-2D and 2.5D pixel art with billboard sprites](https://www.spritecook.ai/blog/hd-2d-2-5d-pixel-art-billboard-sprites). Read it for the pictures, the clip and the working Godot code. This page is our own summary with extra checks.

For a painted 2D plate without a 3D camera, use [generate2dmap-hd2d-presentation](generate2dmap-hd2d-presentation.md) instead.

## Before you start

- Find the engine and renderer, how ground and props are drawn, the art and window sizes, the camera and any light, water or wind code.
- A pure 2D project has to move its drawing into a 3D scene. Explain what that changes and ask first.
- Ask before adding god rays, reflections or wind that nobody requested, and before redrawing art.
- Reuse the ground and sprites as they are.

## Build order

Give each step its own switch and finish it before the next: camera tilt, standing cards, fixed size, sun and shadows, glow, tilt-shift, reflections, wind. With everything off and the camera pointing straight down, the old flat game must come back. That is the regression test.

## Camera

The ground is one flat textured plane. The camera only pitches, and orbits its target at a fixed distance:

```text
position = target + distance * (0, sin(tilt), cos(tilt))      # y up, +z toward the camera
fov_v    = 2 * atan(visible_art_rows * meters_per_art_px / 2 / distance)
```

Tested setup: tilt 32 degrees, distance 15 m, 1 art pixel = 1/32 m, 270 art rows. That gives a vertical field of view of 31.42 degrees and exactly 4 screen pixels per art pixel at 1080p. Choose the row count so the screen height divides into a whole number. Scale every distance on this page if your meters per art pixel differ.

## Cards

| Card orientation | Height of a 40 px sprite on screen | Result |
|---|---|---|
| Copies the full camera rotation | 160 px | Exact 4 by 4 blocks, as drawn |
| Turns around the vertical axis only (`Fixed Y`) | 142 px | Too short, uneven pixels |
| Lies on the ground | 79 px | Squashed |

- Copy the full camera rotation and pivot at the bottom center, about 1 mm above the ground.
- Fixed size: multiply the card's scale by its depth along the camera's forward axis divided by the focus distance. Without this, a sprite 2.1 m behind the target drops from 4 to 3.58 screen pixels per art pixel.
- Snap sprite positions to whole art pixels and use nearest filtering.
- Cards in one row share a plane and flicker where they overlap. Nudge each one toward the camera by a tiny amount that grows with its x position, about 0.0005 art pixels per art pixel.
- Use an alpha test at 0.5, not alpha blending. Blended cards cast no shadow.
- Keep cards unlit. The sun lights only the ground.
- Water, rugs, paths and anything drawn from straight above stay flat on the ground.

## Shadows

In the shadow pass the active view is the light's. The card must still use the **main camera's** rotation and depth scale there, or the shadow gets the wrong shape. Godot's built-in `fixed_size` on `Sprite3D` has this fault.

Tested light: direction (-0.55, -1, -0.40), color (1, 0.925, 0.77), energy 1.3, ambient (0.62, 0.7, 0.85) at 0.3, shadow bias 0.02, normal bias 0, shadow distance 40 m.

## Effects

| Effect | Starting point |
|---|---|
| Glow | Threshold 0.4, intensity 1.2, screen blend, linear tone mapping |
| Tilt-shift | Sharp from 13 to 17 m, near blur over 2 m, far blur over 6 m, amount 0.1. Keep the player inside the sharp band |
| Reflections | Flipped flat copy starting at the feet, length divided by `sin(tilt)`, 55% opacity, slight blue tint, drawn only inside the water mask |
| Wind | Shift each row sideways by whole art pixels, from zero at the bottom row to 0.5 to 1.7 px at the top. Give each plant a phase from its position. Widen the quad so the moving top is not cut |
| God rays | A few faint slanted bands added over the frame. Volumetric fog with the sun behind the camera only adds haze |

## Engine notes

- **Godot:** `Sprite3D` with an offset of half its height and a spatial shader in `material_override`. The override ignores the sprite's own billboard, filter, alpha and texture settings, so the shader needs its own nearest-filtered texture and alpha test. Build the card's matrix from `MAIN_CAM_INV_VIEW_MATRIX`, which stays the main camera in the shadow pass. Raise `extra_cull_margin`, because the engine does not know the shader moved the card.
- **Unity:** a quad with alpha clipping and shadow casting on, rotation copied from the camera, and URP Depth of Field for tilt-shift.

## Watch for

- A camera-facing card leans back. Its top sits `height * sin(tilt)` behind its feet, so tall sprites can cut into 3D walls behind them. Leave space or keep buildings as cards too.
- Fixed size changes only the picture. Collision, footprints and interaction ranges stay in ground units.
- A top-down building that shows mostly roof looks tipped over when it stands. It may need a new front view, so ask first.
- Fixed size is measured from the card's feet. Skip cards whose depth is zero or negative.

## Check

- At the target, every art pixel is one solid 4 by 4 block at 1080p.
- A sprite farther back keeps the same pixels per art pixel.
- The shadow matches the silhouette projected along the sun direction. Test it with a shadow-only copy.
- The bottom row of a swaying plant never moves.
- Reflections change nothing outside the water.
- Frame time is acceptable on the weakest target device with all cards on screen.

The camera, card height and fixed-size numbers were recalculated for this page and match the guide. The lighting and effect values are the guide's and were not run here.
