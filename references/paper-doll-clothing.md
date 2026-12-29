# Paper Doll Clothing: One Body, Many Outfits

Use this when players change clothes or many NPCs should look different. Each garment is a transparent layer that fits every frame of one shared body.

The method follows `nb3-pixel-paperdoll-craft` in [nb3-pixel-craft](https://github.com/cayden970207/nb3-pixel-craft) by cayden970207 (code and text MIT, bundled samples CC0) and the author's article on making Pixel Valley. Written in our own words. The tool was not installed or run for this page. The art of the game Pixel Valley is not free to use.

## The idea

**A garment is a dressed sheet minus the blank body.** Paint the whole body sheet with the new clothes, subtract the body, and only the clothes remain, already in the right place in every frame.

## Decide the poses first

Every pose added later must be drawn again for **every** garment. So fix the list before the second garment. The source uses 56 cells of 64 x 64:

- Walking in five directions with 8 frames each. The other three directions are mirrored.
- 8 poses from the front and 8 from behind, such as sitting, drinking, reading, working, reaching up.

New actions come from timing and a small object in the hand, not from new poses. See the experience toolkit's guide on living NPC motion.

## Make a garment

1. **One design picture** of the garment from all sides. It is cheap to repeat, so agree on it here.
2. **Fill the whole sheet in one order**, with the design as reference. Separate orders give separate shirts.
3. **Subtract the body** and split the result, for example top and shoes. Keep only garment pixels and their new outline. A plain subtraction also keeps shadows that the garment throws on the body, and these carry the underwear color.
4. **Check every row at 3x**, then try it with all hair, hats, trousers and skin tones.
5. Replace only a bad row.

The blank body wears an underwear color that no garment may use. In the source it is turquoise, so blue-green clothes would get holes. Shoes must not have the color of skin, for the same reason.

Hair, hats and faces are simpler: the head keeps its shape, so draw five directions and place them on the head point of each frame.

## Layers

Usual order from back to front: body, face, shoes, trousers or skirt, top, hair, hat, object in the hand. Write exceptions as data per direction: a backpack is behind the body from the front and before it from behind.

- All layers have the same cell size, the same frame numbers and the same ground point.
- **One clock drives all layers.** If each layer plays its own animation, clothes slip by a frame.
- For many characters on screen, join the chosen layers into one sheet when the outfit changes.
- Save the outfit as names or numbers, never as a finished picture.

## Typical mistakes of image models

The author counted these over about a hundred garments:

- About 1 sheet in 5 had a front row whose last frames show the **back**.
- About 1 in 13 had long sleeves that became short when sitting.
- One-sided things such as a bag or badge change sides when a row is mirrored. Draw all eight directions or leave them out.

## Limits

- The bundled body has no lying pose, and painted clothes sit in four diagonal directions only.
- Its author names about US$0.05 per garment for two pictures. Tell the user the price and wait for a yes.
- Ready clothes with their own licenses: [lpc-character-generator](lpc-character-generator.md).

## Check

- No skin or underwear shows at the edges in any frame.
- No pixel is half transparent.
- The widest skirt and the largest hat stay inside the cell.
- Ten random outfits walk, sit and turn without slipping.
