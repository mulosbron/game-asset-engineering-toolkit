# Radiance Cascades: 2D Global Illumination

Real-time 2D lighting where every glowing pixel is a light in its own shape and every solid pixel casts a soft shadow. It needs several GPU passes per frame.

> Credit: explanation, settings and measurements from SpriteCook's guide [Radiance cascades in 2D](https://www.spritecook.ai/blog/radiance-cascades-2d-global-illumination), which has tested Godot 4.6 shaders and a download. Use it as the reference implementation.

## Is it worth it

| Need | Use |
|---|---|
| A few torches with wall shadows | The engine's 2D lights, or shadowcasting in procedural-world-engineering-toolkit |
| Glow on effects only | [additive-blending-2d](additive-blending-2d.md) |
| Neon, lava or screens lighting a whole scene, many moving lights | Radiance cascades |

Ask which layers glow and which block light before building.

## Passes

1. **Scene texture** at art resolution: rgb is emitted light, alpha is 1 where light stops. Glowing pixels also block.
2. **Jump flood** to a distance field: each pixel stores its nearest solid pixel. Steps start at the largest power of two below the longer side and halve to 1.
3. **Cascades** from the last to the first. Cascade `i` has a probe every `2^i` px, `4 * 4^i` rays, and covers distances from `(4^i - 1) / 3` to `(4^(i+1) - 1) / 3` px.
4. **Merge:** a ray that hits keeps its light. A clear ray takes the average of its 4 child rays from the cascade above, blended over the 4 nearest upper probes. Trace one ray toward each upper probe to avoid ringing.
5. **Result:** the average of the 4 rays in cascade 0 is the light at that pixel. Multiply the art by it, and let glowing pixels keep at least their own color.

## Settings

- Cascade count: `ceil(log4(3 * diagonal + 1))`, which is 6 for 224 x 288 and for 480 x 288.
- Pad the light buffer to a multiple of `2^(count - 1)` px, 32 for 6 cascades. Do not pad the game view.
- Each cascade texture is twice the scene size, one tile per ray direction.
- March by the distance field minus 1 px, at least 0.5 px, at most 256 steps.
- Fog `exp(-distance / 32)` keeps lights local. Without it the scene turns evenly bright.
- Expose fog, light strength, sky color and side color as settings.

The guide measured 17 passes at 0.58 ms for 224 x 288 and 1.20 ms for 480 x 288 on an RTX 4080. Measure on the weakest target device before committing.

## Traps

- Use 16-bit float targets for every pass. 8-bit clips light and breaks stored positions.
- Force the pass order. A pass that reads last frame's texture leaves light trailing behind moving lamps.
- Convert to linear color once. Godot HDR viewports already hand linear values to the shader.
- Read with exact texel fetches and write with blending off.
- Walls only show their own glow. Light their faces from the average of empty pixels within about 3 px.

## Check

- Compare a small scene with brute force: 1,024 rays per pixel. The guide saw a mean difference of 3.4%.
- A wall between a lamp and a spot darkens that spot.
- A moved lamp lights its new place in the first frame.
- With the system off the game looks as before.
