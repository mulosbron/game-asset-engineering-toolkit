# Pixel Forge: A Weapon Picture Becomes a Pixel Item

[Pixel Forge](https://pforge.nineheavens.online/) is a free web page that turns one picture of a weapon into a pixel art game item. Its page says it is written in [Blood](https://blood-lang.org/), uses plain code, and gives the same item for the same picture.

Checked by reading the page on 2026-12-29. No picture was put in and no pack was saved for this page. We found no public source code. It calls itself early, so keep your exported files.

## What it offers

- Styles: drawn, damascus, gold, rust, frost, ember, runes.
- Sizes: 32, 48, 64, 96 and 128 pixels.
- Icon, item in a hand, item on the ground, a swing and 8 directions.
- A ZIP pack for Godot 4.

The page says the picture stays in the browser. When we opened it, we saw only its own files being loaded, but we did not test this with a picture.

## When to use it

For a quick set of swords, axes, hammers, staffs, shields, keys or bottles in one style. An agent can prepare the pictures and check the files. The user works on the page, or agrees that the agent does.

For full control or many items at once use [image-to-pixel](image-to-pixel.md), for swing effects [slashfx](slashfx.md).

## Steps

1. Take **one** item, flat from the side, on a plain background.
2. Choose the size that the game already uses. Do not scale later.
3. Compare two styles next to the player character.
4. Save the pack, then check it in Godot with filtering off.

## Limits named by its author

- Busy photos, people, cars and houses do not work.
- The back is a mirror of the front.
- Lines thinner than a pixel, such as a bowstring at 32, break up.

## Rights

The page says that what you make is yours, but also that an item made from someone's art **is still their design**. The demo uses a sword from ELDEN RING. That is fine for looking, **not for a game you publish**. Use your own drawing, your own photo of a plain object or a CC0 picture, and write down where it came from.

## Check

- The outline is clear at real size on light and dark ground.
- The grip sits in the hand in all 8 directions.
- Pixel size and light direction match the other items.
- Text and marks on the item read correctly from both sides, since the back is mirrored.
