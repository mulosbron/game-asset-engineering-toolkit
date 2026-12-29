# Isometric Pixel Scale: One Ruler for Everything

Use this before making characters, houses and props for an isometric pixel game, so that doors, chairs and people fit without scaling.

The ruler comes from [nb3-pixel-craft](https://github.com/cayden970207/nb3-pixel-craft) by cayden970207 (code and text MIT). Written in our own words. We recalculated the formulas.

## Camera

- Orthographic, turned 45 degrees, **looking down at 30 degrees**.
- Floor lines then rise 1 pixel for every 2 across, because `sin(30) = 0.5`. On the picture this line has an angle of 26.57 degrees. Both numbers describe the same view.
- "True isometric" at 35.264 degrees gives 0.577 and uneven stairs of pixels.

## Meters to pixels

At 32 pixels per meter, a box of `W x D x H` meters becomes:

```text
width  = (W + D) * 22.6
height = (W + D) * 11.3 + H * 27.7
```

For another scale `p`: `p * cos(45)`, `p * cos(45) * sin(30)` and `p * cos(30)`.

Examples:

- A shelf of 1 x 0.5 x 1.2 m needs about 34 x 50 pixels.
- A person 57 pixels tall is about 2.06 m by this ruler. Game characters are often a little large. Measure doors and seats against **the character**, see [seated-characters-and-furniture](seated-characters-and-furniture.md).
- A rail along a wall must be about 0.09 m thick to keep 2 pixels. Thinner parts vanish.

## Floor tiles and input

A tile of 1 x 1 m would be 45.3 pixels wide, which does not fit a pixel grid. Choose the tile first:

| Tile on the picture | Side on the floor |
|---|---|
| 32 x 16 | 0.707 m |
| 64 x 32 | 1.414 m |

For keyboard or stick input `(x, y)` with y pointing down, use `floor = normalize(x + y, y - x)`. Right moves straight right on the picture, and right plus down follows a floor line. Move in floor coordinates and convert to the picture last. Equal floor speed then looks like this:

| Direction on the picture | Speed on the picture |
|---|---|
| Left, right | 1 |
| Along a floor line | 0.71 across and 0.35 down |
| Up, down | 0.5 |

To make boxes with [flat2iso](flat2iso.md), draw front and side at 22.6 pixels per meter in width and 27.7 in height.

## Rules for all assets

1. One art pixel is one picture pixel. No scaling, turning or smoothing after that.
2. Edges are clear or solid, nothing between.
3. One outline color family, such as dark plum or brown, not pure black.
4. Three or four tones per material, with light from the same side.
5. Decide the number of colors per prop. The source aims at 18 to 30.
6. Pink or red things are cut from a **green** background, others from magenta.

## Shape in 3D, surface by hand

- A gray 3D model gives exact furniture, vehicles and buildings. Paint may follow, but compare the outline afterward. The source wants 90 percent overlap.
- Leaves smaller than about 0.4 m turn to noise. Draw trees and flowers by hand.
- Avoid the shoe box: use different wall heights, two or three floor levels and at least one round or slanted part.
- Check the gray model at 200 percent for gaps, crooked parts and narrow paths before painting.

For day and night, render the same model again with other lights and move nothing. Finish one light completely before starting the next.

## Check

Put each new asset beside the main character, a door and a chair, at 1x and 3x:

- The person fits through the door and the feet reach the floor when sitting.
- Lines continue from tile to tile.
- Pixel size, outline and light match the best finished asset.
