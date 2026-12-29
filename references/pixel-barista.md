# Pixel Barista: Painted Characters, Isometric Places and Living Water

[Pixel Barista](https://github.com/cayden970207/pixel-barista) is a collection by cayden970207. Its skills guide an agent through pixel characters, isometric scenes and animated water. Code and text are MIT, the example pictures CC0.

Checked by reading its documentation on 2026-12-29. Not installed, and no picture was ordered for this page.

| Need | Skill | Cost |
|---|---|---|
| Walking characters in 2, 4 or 8 directions, pets, actions, clothes, props | [nb3-pixel-craft](https://github.com/cayden970207/nb3-pixel-craft) | Pictures from Nano Banana 3 |
| A place built by code in Blender, with morning, sunset and night, walkable ground and depth | `nb3-pixel-scene-craft`, now **inside nb3-pixel-craft**. The old repository gets no updates | Free |
| A painted place from a gray 3D model or a flat plan | The same skill, second way. Do not mix the two ways | Pictures |
| Furniture, stalls, vehicles, birds, fish | `nb3-pixel-prop-craft`, in the same repository | Free by code, or pictures |
| Clothes to change, people on chairs | `nb3-pixel-paperdoll-craft`, in the same repository | Free samples, new clothes need pictures |
| Moving water, walkable ground and hiding behind objects, for Godot 4 or the web | [pixel-water-and-25d-layers](https://github.com/cayden970207/pixel-water-and-25d-layers) | Free |

The author names about US$0.025 per picture: 0.15 for a character walking in 8 directions, about 1.05 for a painted 1280 x 720 scene. Failed pictures cost too. **Tell the user the number of pictures and the price, and wait for a yes.** The user enters the key.

Local ways without this: [generate2dsprite](generate2dsprite.md), [flat2iso](flat2iso.md), [pixel-art-pond-water](pixel-art-pond-water.md).

The lessons that work without these skills have their own pages: [isometric-pixel-scale](isometric-pixel-scale.md), [paper-doll-clothing](paper-doll-clothing.md) and [seated-characters-and-furniture](seated-characters-and-furniture.md). How fast people walk, breathe and act is in the experience toolkit's guide on living NPC motion.

The author's own limits: only the art is covered, not the game. Of the 14 everyday actions only tea drinking was tested with real pictures after the last redraw, so try one direction of any other first. Night light works best outdoors. In a reply the author also said that GPT image models gave jumping frames, so another image model needs its own test.

## Lessons worth using with any tool

**Scenes**

- Solve the space in gray 3D first: depth, steps, roof edges, things in front of other things. Paint cannot repair a flat box.
- Keep the character's height the same everywhere. Make a room larger, never the furniture smaller.
- Leave trees out of the gray model and add them as separate sprites, so that they do not look like blocks.
- Start with one small scene of 640 x 360. Approve the first tile at 300 percent before ordering the rest.
- When painting tile by tile, let neighbors overlap and check seams, colors and missing objects after joining.
- Repair one sign or window as a small patch. Sending the whole picture again changes everything.

**Small animals without a skeleton**

- Draw all poses of one bird or crab in **one** order. Four orders give four different animals.
- Line up the frames by a part that never changes, such as the beak, or the lowest row for walkers. Lining up by the middle makes them tremble.
- A fish can be one side view whose columns move by whole pixels: about 4 percent of its length when calm, 10 when fast, never above 12, or the outline breaks.
- Anything larger than a door, such as a whale, needs a real backbone.

**Water**

- Move in steps, about 7 pictures a second for sea and streams and 9 for waterfalls. Snap to whole pixels. Smooth 60 fps water looks foreign in pixel art.
- Remove painted foam from the still picture first, or it shows twice.
- Split a scene into picture, water mask, walkable ground and depth.
- Sort by the foot's position plus height. Floors and bridges never cover the feet.

## Steps

1. Ask for view, size, style and budget. Compare with the characters already in the game.
2. Install after the user agrees: `npx skills add cayden970207/nb3-pixel-craft`.
3. Work in a project folder, not in the skill's folder.
4. Test one direction or one tile, show it large, then continue.
5. Put it in the game and walk through it.

## Check

- The head does not shake and feet do not slide.
- No visible seams, soft edges or half pixels at real size.
- The character passes correctly in front of and behind everything.
- Actual cost is written down.
