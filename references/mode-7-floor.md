# Mode 7 Floor

A floor to race or fly over, drawn from one flat top-down image as on the SNES. Each screen row below the horizon is one straight slice of the map.

> Credit: technique and tested setup from SpriteCook's guide [Mode 7 explained](https://www.spritecook.ai/blog/mode-7-pseudo-3d-floor), which has a video and a tested Godot shader.

For standing sprites on a real 3D plane use [hd2d-billboards](hd2d-billboards.md).

## Floor math

Camera values: map position, heading, height, pitch down, focal length in screen pixels. `cx, cy` is the screen center and `py` the pixel center.

```text
dz    = -focal * sin(pitch) - (py - cy) * cos(pitch)     # floor when dz < 0
t     = height / -dz                                     # map px per screen px on this row
along = focal * cos(pitch) - (py - cy) * sin(pitch)
world = camera + t * (along * forward + (px - cx) * right)
```

`t` is constant per row, so a CPU version computes one start and one step per row. The horizon is at `cy - focal * tan(pitch)`.

To place a sprite, take the vector from the camera to its ground point, with `ahead` along forward and `z` its height:

```text
depth = ahead * cos(pitch) - (z - height) * sin(pitch)   # hide when <= 0
x = cx + focal * side / depth
y = cy - focal * (ahead * sin(pitch) + (z - height) * cos(pitch)) / depth
scale = sprite_height_in_map_px * focal / depth / texture_height
```

## Tested setup

320 x 180 screen, 1280 x 1280 map, focal length 200 px, height 24 map px, pitch 6 degrees. Scale focal length with screen width.

| Row | Distance (map px) | Step (map px per screen px) |
|---|---|---|
| 84 | 310.2 | 1.555 |
| 113 | 106.5 | 0.542 |
| 179 | 41.4 | 0.218 |

The horizon is at 68.98. These values were recalculated for this page.

- **Shimmer:** build half-size copies of the map by averaging 2 x 2 pixels and read level `clamp(floor(log2(t)), 0, 3)`.
- **Haze:** `1 - exp(-max(d - 220, 0) / 640)`, rounded to 16 steps. Fade the lowest 9 sky rows into the same color, or a seam shows. Tint sprites by the same amount.
- **Sky:** scroll the strip by its full width per full turn.
- **Sprites:** sort far to near and cap the scale at about 1.25. Keep scenery away from the road.

## Traps

- Wrap map coordinates with a float `mod`. Integer `%` on negatives is undefined in shaders.
- Use point filtering, no compression and no automatic mipmaps.
- Do not roll the camera. Bank the player sprite instead.
- Collision and laps run on the flat map, never on screen positions.

## Check

- Row 68 is sky and row 69 is floor in the tested setup.
- At 90 degrees pitch the view is a plain top-down map.
- The map repeats past every edge.
- A sprite's lowest row sits on the floor row of its ground point.
