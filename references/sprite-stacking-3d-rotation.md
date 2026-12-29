# Sprite Stacks with Full 3D Rotation

Bank, pitch and roll a sprite stack without it vanishing edge-on. A normal stack only turns around the vertical axis. This treats each opaque pixel as a solid voxel and draws its visible faces.

> Credit: technique and test values from SpriteCook's guide [Sprite stacking with full 3D rotation](https://www.spritecook.ai/blog/sprite-stacking-3d-rotation), which has working JavaScript and Godot code.

If the object only turns left and right, stay with [sprite-stacking](sprite-stacking.md). It is far cheaper.

## Steps

1. Read the slice sheet from left to right, ground first. Store color and a separate filled flag, because opaque black is valid. Reject incomplete slices.
2. Cache only the faces that have an empty neighbor. If layers can move apart, keep both horizontal faces between them.
3. Keep moving parts such as rotors as separate stacks with their own pivots.
4. Each frame, rotate around a fixed center: local spin, roll, pitch, then world yaw. Use an orthographic camera.
5. Draw every part into one shared depth buffer. Sorting by slice index fails once the object rolls.
6. Sample 4 x 4 points per art pixel. Fill the pixel when at least 8 of 16 are covered, and give it the most frequent color. Break ties by the lowest packed RGB value.
7. Draw one 1 px outline around the finished silhouette and place it at a whole pixel with nearest filtering.

Averaging colors instead of voting adds colors that are not in the palette.

## Art

Give the underside its own colors, because rolling shows it. Leave real gaps, for example between skids and cabin, by modeling the parts separately. Ask before generating missing art.

## Cost

Work grows with visible faces and samples. Keep it to a few hero objects, or bake the needed angles to a sheet with [pixel-art-rotation](pixel-art-rotation.md). Offer a switch back to the flat path.

## Check

- One voxel has 6 faces. Two joined voxels have 10. Two stacked voxels with separation on have 12.
- Seen from straight above, a 5 x 9 x 3 block measures 5 x 9, and 3 x 9 after a 90 degree roll, with the outline off.
- Every whole degree of roll shows something, and 360 equals 0.
- Two overlapping parts give the same picture in either draw order.
- No color is outside the palette and the outline color.
