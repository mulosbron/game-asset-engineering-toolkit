# Seam Carving: Fit Pixel Art to Any Shape

Turn one finished scene into store capsules, covers and phone screens without cropping the subject or squashing pixels. The carver removes or copies the least noticeable paths of whole pixels.

> Credit: workflow and Steam numbers from SpriteCook's guide [Seam carving for pixel art](https://www.spritecook.ai/blog/seam-carving-pixel-art), which has tested Godot code. The forward energy method is by Rubinstein, Shamir and Avidan (2008).

## When it works

Good: open sky, ground or water between subjects. Bad: art that is busy edge to edge, which looks squeezed at any width. Then extend or repaint the background instead.

## Steps

1. Find the art's own resolution. Carving an upscaled export cuts through big pixels.
2. Make a mask of the same size with characters, buildings and other fixed objects in white. Use silhouettes in busy art. If a masked row is wider than the target, stop and tell the user.
3. Find a vertical seam: one pixel per row, moving at most one column between rows. Its cost is the color difference between the pixels that become neighbors, plus a huge cost on masked pixels.
4. Remove it and repeat. Save the original column of every seam, in order.
5. Any narrower width skips the first `n` seams. A wider one copies the first `k` seams of the same order. Never insert seams one at a time, or the same path is copied again and again.
6. Scale up with nearest neighbor and crop the last few pixels to the exact size, taking them from the sky.
7. Place the title and logo after carving.

```text
edge  = diff(left, right)
up    = M[y-1][x]   + edge
upL   = M[y-1][x-1] + edge + diff(above, left)
upR   = M[y-1][x+1] + edge + diff(above, right)
M[y][x] = min(upL, up, upR) + mask_cost
```

## Steam widths

`width = round(rows * capsule_w / capsule_h)`. For art 119 rows tall:

| Capsule | Size | Width in art pixels |
|---|---|---|
| Small | 462 x 174 | 316 |
| Header | 920 x 430 | 255 |
| Main | 1232 x 706 | 208 |
| Vertical | 748 x 896 | 99 |
| Library | 600 x 900 | 79 |

Check Valve's current size list before exporting. To carve height, transpose the image, run the same code and transpose back.

## Traps

- Run it offline and save the order. Finding seams takes seconds, replaying them takes milliseconds.
- Read pixels into an array once. Per-pixel engine calls are very slow.
- Widening by `k` needs at least `k` saved seams.

## Check

- Output contains only colors from the original.
- No masked pixel is removed or copied.
- Zero seams returns the original exactly.
- A debug image with seams in red shows them in flat areas.
