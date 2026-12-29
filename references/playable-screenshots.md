# Playable Screenshots

Hide a small game state in the artwork of every frame, so an ordinary screenshot loads the game at that moment, even after JPEG compression.

> Credit: idea, code layout and test values from SpriteCook's guide [How to hide a game save in a screenshot](https://www.spritecook.ai/blog/playable-screenshots), which has a playable example with JavaScript and Godot code.

## Fit

Good for small arcade states, shared challenges and bug reports. Not a replacement for save files: only a few bytes fit, and players can forge them. Never grant rewards, scores or currency from a screenshot.

Tell players that their screenshots carry game state. Store only gameplay values, never names, accounts, locations or device data.

## Model

1. Choose the smallest state that can be restored at the end of one simulation tick. Rebuild deterministic things, such as hazards, from tick and seed.
2. Pack it with fixed field widths. Gray code each field so a small reading error stays small. Append a 16-bit CRC.
3. Add error correction, for example extended Hamming words, and spread each word across the image.
4. Record the bits by making small patches of one art strip slightly lighter or darker, about 8 of 255. Draw a fresh copy of the strip each frame, last, so effects never cover it.
5. To load, find two contrasting landmarks for scale and origin, compare each patch with the clean art, and pick the most likely message.
6. Validate everything before touching the running game: CRC, field ranges, ambiguous matches, dead states. Then load paused until the next input.

Reference layout: 88 bits in 8 groups of 11, each a 16-bit word, on a grid of 32 x 4 patches of 5 x 6 px in a 180 x 180 image.

## Interoperability test

The guide's example packs wave 1, tick 340, hp 1, boss hp 3, x 44, facing 1 and swing 6 into 72 bits. With CRC-16 polynomial `0x1021`, start `0xb512` and least significant byte first, it gives:

- data `0101fe423a02014000`
- CRC `5968`

Both were reproduced for this page. Exact field order and bit layout are in the guide.

## Check

- All fields survive a lossless capture and a JPEG at quality 0.65 at 4x scale, read by a fresh decoder that has only the image and the clean art.
- A clean strip, a cropped image and random photos are rejected without changing the current run.
- The pattern is not visible at normal viewing distance.
- Old screenshots still load after art changes, or fail with a clear message. Keep a versioned reader.
