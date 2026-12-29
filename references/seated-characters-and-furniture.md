# Seated Characters and Furniture: No Floating, No Clipping

Use this when 2D characters sit, lie, stand at counters or walk through doors, above all in an isometric or angled view.

Rules and measurements come from `nb3-pixel-paperdoll-craft` in [nb3-pixel-craft](https://github.com/cayden970207/nb3-pixel-craft) by cayden970207 (code and text MIT). Written in our own words. The tool was not installed or run for this page.

## Two points instead of one

| State | Anchor | Lies on |
|---|---|---|
| Standing, walking | The ground point between the feet | The floor |
| Sitting | **The hip**: lowest row of the bottom, behind the knees | The middle of the cushion |
| Lying | A point on the back | The mattress |

A seated figure placed by its feet floats or sinks. Never use the lowest pixel either, because a foot stepping toward the camera lies lower than the ground point.

Store both points with the sprite. In the source's 64 x 64 cell the ground is at column 32, row 58, and the hip at column 32, row 45. Mirrored frames use column 31.

**Leave room below the ground point.** The feet of a person who sits facing us come forward, and so lie lower on the picture. In our test they reached 9 pixels below the ground row, while a 64 pixel cell with the ground at row 58 has only 5. Use a taller cell, such as 64 x 72 with the ground at row 61.

## Heights that fit

For a figure 57 pixels tall in the view of [isometric-pixel-scale](isometric-pixel-scale.md):

| Seat | Table | Counter | Door opening |
|---|---|---|---|
| 13 px | 21 px | 25 px | 58 px at least |

Measure the door with the tallest hair or hat, one pixel of breathing and about 4 pixels of air. In our test a figure with hair and outline was up to 62 pixels tall and needed a door of about 68.

**A seat is as high as the knee**, exactly the 58 minus 45 rows from above. For another figure measure its knee. The author tested only this size, and the values for other sizes are calculated.

## Every seat is two pictures

The person is drawn between the back layer and the front layer.

| Person looks | Front layer |
|---|---|
| Toward us | Only the near armrest |
| To the side | The near armrest |
| Away from us | Backrest, near armrest, near legs, and the part of the cushion that hides the shins |

The surest way to split a chair is by depth: compare it pixel by pixel with a seated gray figure, and put every pixel nearer to the camera in the front layer.

A door works the same way: the near post and the beam are in front. A counter is one piece, with the seller behind and the guest before it.

**Sorting by the lower foot fails for long things** such as sofas and counters. Compare the floor areas. With floor axes x and y that both grow toward the camera, A is behind B when `A.max_x <= B.min_x` or `A.max_y <= B.min_y`. Sort all objects by these pairs (a topological sort).

## Sitting down

1. Walk to a free point in front of the seat.
2. Turn around and stand for about 0.2 seconds.
3. Switch to the seated state with the hip on the cushion. Do not slide.
4. To get up, switch back to standing on **the same point**, then walk.

Sitting is a state of the game, not a frame inside the walk. Never mix foot-anchored and hip-anchored frames in one loop. Reserve the seat before walking there, and release it when the person leaves or is interrupted.

## Details

- Two people on a sofa need enough distance for their shoulders. The one farther away is drawn first.
- A cup is its own small sprite with a grip point, laid on the hand point of each pose. When the body hides the hand, draw the cup before the body.
- The shadow is a flat ellipse on the ground point. It stays when the body bobs. A seated person needs none.

## Check

Test with a plain gray figure first, then with clothes. Test every seat, every direction and two neighbors:

- Hip on the cushion, feet on the floor.
- Right seat, right direction, only one person per seat.
- Standing points are walkable and not inside furniture.
- Nobody covers an armrest that should cover them.
- Look at it at 3x. Numbers do not see a sleeve cutting through an armrest.
