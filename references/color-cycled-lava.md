# Color-Cycled Lava

Make flat pixel art lava flow without moving a pixel: each lava pixel keeps its place and its color steps through a short ring. Also fits acid, magma cracks, neon and waterfalls.

> Credit: technique and tested values from SpriteCook's guide [Pixel art lava with color cycling](https://www.spritecook.ai/blog/pixel-art-lava-color-cycling), which has the clip and tested Godot code.

## Model

1. Draw the flat look first: a fall with vertical stripes, a pool with depth bands whose borders roll slowly.
2. Put an index map sprite on top. Red is the pixel's start position in its ring, green the ramp row, blue the ring length, alpha whether it cycles.
3. A ring holds a few colored entries and the rest clear, so a streak passes and the flat look returns.
4. Show entry `(start + ring - step mod ring) mod ring`, with `step = floor(time * 12)`. Always whole steps, never a blend.

Bake the start so it grows by one entry every 3 px along the flow: down the fall, and away from the fall in the pool. Everything then moves 3 px per step.

## Starting values

Tested on a 480 x 270 side view with a 64 px wide fall. Sizes are art pixels.

| Part | Values |
|---|---|
| Fall streaks | About 45% of columns, 1 px wide, 2 to 4 entries long, ring of 12 to 18 with its own start per column |
| Pool dashes | Rows 4, 7, 12, 17, 24, 31 and 38 px below the surface, ring 13 to 19, 2 to 4 bright entries plus 1 darker, different starts left and right of the fall |
| Colors | Crust `#3e1a20`, reds `#b0281c` `#de481e`, oranges `#f67422` `#fc922c` `#ffb238`, yellows `#ffde60` `#fff0a0`, white hot `#fffadc` |
| Ramp texture | 32 x 16 px, one color pattern per row |

Then add, in this order: a 2 px crust along the banks with a few floating pieces, three hard bands of red light on nearby rock, a foam crown where the fall lands, and embers that shrink from 2 px to 1 px while they cool.

## Traps

- Import the index map lossless, nearest, without mipmaps or sRGB conversion. In Godot also turn off `process/fix_alpha_border`.
- Keep the ring math in integers with positive operands. A float `mod` can return the ring length itself, and `%` of a negative number is undefined in GLSL.
- One shared ring for all columns looks like a scrolling texture.
- Cut the lava where rock stands in front of it.

## Check

- A pixel looks the same at step `s` and `s + ring`.
- Between two steps each streak moves exactly 3 px.
- No color appears outside the bands and the ramp.
- Hiding the cycling sprite leaves the flat look unchanged.
- For a seamless clip, every ring length divides the loop length.
