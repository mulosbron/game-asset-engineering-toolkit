# Sprite Shadows for 2D Characters

Ground shadows for characters that look pasted on, or whose landing spot is hard to read. Four kinds share one rule: the shadow stays on the ground and only the sprite rises.

> Credit: based on two SpriteCook guides: [4 ways to give a 2D sprite a shadow](https://www.spritecook.ai/blog/2d-sprite-shadows-blob-drop-skewed) and [Pixel art cast shadow from your sprite](https://www.spritecook.ai/blog/pixel-art-cast-shadow-from-sprite-godot-unity). They have videos and tested Godot 4.6 and Unity 6 code.

## Pick one per character

| Kind | Use for | Starting values |
|---|---|---|
| Blob | Any game, the default | Half size 10.4 x 4 px. At a lift of 20 px it is 30% smaller and 35% lighter |
| Drop | Things that jump or fly | The same frame, offset 4 px sideways plus 0.5 px per px of lift |
| Skewed | Outdoor daylight with one sun | Lean -0.45 and squash 0.23 per px of height |
| Dynamic skew | Torches, caves and night | Lean and squash from the light's position, squash at most 0.28 |

Two shadow kinds under one character read as two shadows. If the user did not choose, build the blob and ask before adding more.

## Shared rules

- Keep height off the ground as its own number, `lift`. Draw the sprite `lift` px higher. Never parent the shadow to something that jumps.
- Multiply the ground by the shadow color: `mix(1, shade, alpha)` with shade `(0.40, 0.44, 0.60)`. Black at half opacity turns the ground gray.
- Draw the same animation frame and the same flip as the character, every frame.
- Put the origin on the bottom edge of the feet row. Frames with empty rows below the feet make the shadow float, so trim them or offset the origin.
- Draw shadows just above the ground and below walls, props and characters.
- Render at the game's own resolution so sheared edges stay on the pixel grid.

## Skewed shadow

For a point `h` px above the ground line, with y pointing down:

```text
x' = x + (h + lift) * lean
y' = (h + lift) * squash
```

For time of day move `lean` from -0.75 through 0 at noon to 0.75, with `squash = 0.12 + 0.24 * abs(lean)`. To keep jumps from throwing long shadows toward the camera, limit squash to `12 / (frame_height + lift)`.

For a dynamic light, point the shadow away from the light, lengthen it with distance up to a limit, and shorten it when the light is directly beside the character.

## Engines

- **Godot:** `draw_set_transform_matrix(Transform2D(Vector2(1, 0), Vector2(-lean, -squash), origin))`, with a `canvas_item` shader in `blend_mul`.
- **Unity:** a Transform cannot shear. Use a second `SpriteRenderer` whose shader moves the vertices, with `Blend DstColor Zero`. Copy sprite and flip in `LateUpdate`. The pivot must be at the feet.
- `LightOccluder2D` and URP `Shadow Caster 2D` make light shadows across the screen, not this ground shadow.
- Linear color space makes the multiply look darker. Tune it by eye.

## Check

- The shadow touches the feet in every frame and both flips.
- It never moves up during a jump.
- A 40 px tall character at squash 0.23 gets a shadow about 9 px deep.
- Ground texture shows through.
- Turning it off restores the ground exactly.
