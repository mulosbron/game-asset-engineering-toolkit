# Pixel Art Fire and Waterfall Loops

Two hand-drawn loops with few frames: a flame in 12 and a waterfall in 8. Both keep their outer place still and move only what is inside.

> Credit: the steps, frame counts and pixel steps come from two picture tutorials by solutionb ([@SolutionB2u](https://x.com/SolutionB2u) on X), made in Aseprite. Written here in our own words. The loop rules and checks are ours.

## The shared idea

Do not redraw the shape each frame. Fix the part that touches the world, then slide simple shapes through it by whole pixels. The loop closes when each shape has moved exactly onto the next one of its kind:

```text
repeat distance = frames x pixels per frame
```

## Fire: 12 frames, 80 ms each

1. **Drop.** Draw one tall drop in a single color with a flat foot and the tip leaning a little.
2. **Gaps.** Erase leaning ovals from the left edge, one deep and one shallow. The gaps make the tongues.
3. **Other side.** Mirror the ovals to the right edge and put them 30 px higher, so left and right never pinch the flame at the same height.
4. **Move.** Lift every oval 5 px per frame. The foot does not move.
5. **Copies.** Make smaller copies for the inner colors. Flip some and start them some frames late, from dark rim to bright core.
6. **Stack.** Put the copies on top of each other on the same foot, add a few 1 px sparks and play.

12 frames of 5 px are 60 px, so ovals on one side stand **60 px apart**, and 30 px is exactly half of that. For a flame of another size, scale the distances together: a 40 px flame may use 8 frames of 2 px, ovals 16 px apart and the other side 8 px higher.

Start each oval high enough that it never cuts into the foot. In our generated test the row on the ground was then the same in all 12 frames.

| Rim to core | |
|---|---|
| Colors | `#702b7d` `#ff4856` `#ff741a` `#ffab28` `#ffdb62` `#fffee8` |

## Waterfall: 8 frames, 100 ms each

1. **Block in** the fall, the foam and the pool as flat shapes. Rocks and plants stay still.
2. **Tall strips.** Shade the fall in vertical strips of different width and tone.
3. **Light** the lip and the foam, and add ripples to the pool.
4. **Streaks.** Slide light and dark streaks down. Give columns different speeds: 4, 5 or 7 px per frame.
5. **Foam and splash.** Roll the foam sideways. Draw 4 splash pictures and hold each for 2 frames.
6. **Finish.** Curl the water over the lip, send rings out through the pool, stack the layers and play.

Each speed needs its own repeat distance, or the loop jumps:

| Speed | Streak pattern repeats every |
|---|---|
| 4 px | 32 px |
| 5 px | 40 px |
| 7 px | 56 px |

One shared 64 px tile works for the 4 px columns only.

| Part | Colors, light to dark |
|---|---|
| Foam and water | `#f7efe7` `#d1e0e8` `#97c3de` `#5199b4` `#21758d` `#115c74` `#083646` |
| Plants | `#c4c48d` `#7e894b` `#3f4d30` |
| Rock | `#b2aeaa` `#626a82` `#384359` `#1f2d40` |

Colors were read from screenshots of the tutorials, so they can be a shade off. Move them to the game's palette.

## Generate the streaks in code

```text
for each column x:
    speed  = one of 4, 5, 7          # fixed for this column
    period = 8 * speed
    for each streak (start, length, color) in this column:
        pixel (x, y) is lit when (y - start - speed * frame) mod period < length
```

Use a mod that is never negative. For a flame, test the pixel against the drop and leave it out when it lies inside an oval at `(offset + 5 * frame) mod 60` above the foot.

## In a game

- Give each torch a random start frame and a slightly different speed, as in [crowd-animation-offsets](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/crowd-animation-offsets.md).
- Keep the pivot at the foot of the fire and at the lip of the fall.
- For a tall fall, repeat the middle and draw lip and foam once. The middle piece must fit every streak period, for example 1,120 px for 32, 40 and 56, so generate it in code or use one speed.
- A few hand-drawn frames suit one torch or fall. For large flowing areas see [color-cycled-lava](color-cycled-lava.md), and for still water [pixel-art-pond-water](pixel-art-pond-water.md).

## Check

- The frame after the last equals the first.
- The row where the fire touches the ground is the same in all frames, and so are the rocks beside the fall.
- The tip may drop back once when a gap passes through it, but the body does not jump.
- No column stands still, and neighboring columns do not all move at one speed.
- Every pixel is on the grid and in the palette.
