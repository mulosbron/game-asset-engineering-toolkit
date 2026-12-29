# Pixel Art Rotation: Turning Sprites to Any Angle

Use this when a top-down ship, turret, car or thrown weapon must face any direction and plain rotation breaks its pixels.

[pixel-perfect](pixel-perfect.md) forbids free runtime rotation of pixel art. RotSprite and baked angles keep that rule, because the final pixels stay on the grid. Plain rotation and rotated stack slices are deliberate exceptions, so note them in the audit.

## Look before you build

1. Engine, language and whether y points down or up.
2. Render resolution: the art's own size, or the screen's.
3. Which sprites turn, their size and which way the art faces.
4. Any aiming code that already exists. Extend it, do not add a second system.
5. The art itself. It must be drawn straight from above. A sprite with a visible front only looks right in one direction, and no method below fixes that.

If the user has not picked a method, show the costs and ask. Do not change project display settings without asking.

## Pick a method

| Method | Looks like | Costs | Good for |
|---|---|---|---|
| Plain rotation | Broken outline at art resolution, tilted pixels at screen resolution | Nothing | Fast spinning or tiny objects, prototypes |
| RotSprite | On the grid, no new colors, thin details shimmer between angles | CPU redraw when the angle changes | A few smooth-turning objects |
| Baked angles | Clean frames that can be fixed by hand, turns in visible steps | One sheet per sprite and a check of every frame | Many units, retro feel |
| Sprite stacking | 3D from every side | Art made as slices, one draw per slice | Vehicles and props. Follow [sprite-stacking](sprite-stacking.md) |

## One heading for all four

Keep a single heading per object in radians, where 0 is up and positive is clockwise. Ease it over the short way round:

```text
target  = atan2(dx, -dy)                       # y down; with y up use atan2(dx, dy)
gap     = wrap(target - heading, -PI, PI)
heading = heading + gap * (1 - exp(-rate * dt))  # rate <= 0: heading = target
```

Skip the update when the target is exactly on the object. A rate near 4.4 per second leaves about 1 degree of a 90 degree turn after one second, at any frame rate. With y up, as in Unity, the z rotation is the heading in degrees with the sign flipped.

`atan2(dy, dx)` is for art that faces right. Using it with art that faces up points the object 90 degrees off.

## RotSprite

1. Set every fully transparent pixel to the same value, `(0, 0, 0, 0)`.
2. Once at load, enlarge the sprite 8 times by running Scale2x three times. Scale2x compares exact colors, so it creates no new ones.
3. For each new angle, sample the enlarged image with the inverse rotation, one nearest lookup per output pixel, at the center of each 8 by 8 block.
4. Redraw only when the heading moved by about a degree.

```text
side = ceil(sqrt(w*w + h*h)) + 2
out_w = side + (side - w) % 2                  # same parity as the art
out_h = side + (side - h) % 2
for each output pixel (ox, oy):
    x = 8*ox + 4.5 - 4*out_w
    y = 8*oy + 4.5 - 4*out_h
    sx = floor( cos(a)*x + sin(a)*y + 4*w)
    sy = floor(-sin(a)*x + cos(a)*y + 4*h)
    out[ox, oy] = big[sx, sy], or transparent when outside
```

**Keep the parity lines.** Without them the canvas and the art can differ by an odd number of pixels. The sprite then sits half a pixel off and is not restored at 0 degrees. This was tested on square art from 8 to 96 pixels: 45 of 89 sizes failed without the lines, including 16 and 20, and none failed with them.

A 48 by 48 sprite becomes 384 by 384 once, then 70 by 70 output pixels per redraw. Scale2x does little on art with many near-identical shades. Reducing the palette changes the art, so ask first.

## Baked angles

Frame `i` of `N` shows the art turned clockwise by `i * 360 / N` degrees.

```text
frame = floor(degrees(heading) mod 360 * N / 360 + 0.5) mod N
```

Use `floor(x + 0.5)`, because some languages round halves to the nearest even number. Sixteen frames give 22.5 degree steps. Bake with the RotSprite steps above, then repair gaps in the outline by hand. Keep the pivot on the same pixel in every frame. The last `mod N` stops angles just below 360 from asking for a frame that does not exist.

## Engine hooks

| Method | Godot | Unity |
|---|---|---|
| Plain | `Sprite2D.rotation` | `transform.rotation` |
| RotSprite | `Image` with `ImageTexture.update()` | `Texture2D.SetPixels32()` and `Apply()`, rows start at the bottom |
| Baked | `Sprite2D.hframes` and `frame` | Swap `SpriteRenderer.sprite` |

When plain rotation must stay on the grid, render the game at the art's resolution: `viewport` stretch mode in Godot, or the Pixel Perfect Camera with its upscale render texture in Unity.

## Check

- From 350 to 10 degrees the object crosses 0 and does not swing back through 180.
- The same turn takes the same time at 30 and 144 fps.
- RotSprite at 0 degrees equals the source art, and square art at 90 degrees equals a clean quarter turn.
- No output color is missing from the source palette.
- With 16 frames, 11.24 degrees picks frame 0, 11.26 picks 1, 180 picks 8 and 348.76 picks 0.
- Hitboxes, muzzle points and shadows follow the heading, not the drawn frame.

## Source

Credit goes to SpriteCook: the four-way comparison, the turn easing and the frame numbers come from its guide [Rotate pixel art: RotSprite, baked angles, sprite stacking](https://www.spritecook.ai/blog/rotate-pixel-art-rotsprite-baked-angles-sprite-stacking), which also has videos and Godot code. This page is written independently and copies none of its text or code. Do not paste code from the guide into a project before checking its terms.
