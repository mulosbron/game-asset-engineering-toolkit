# Pixel Grove: CC0 Animated Sprites in Code

[Pixel Grove](https://github.com/goemon-labs/pixel-grove) is a catalog of small animated pixel sprites drawn by JavaScript instead of stored as pictures: 8,000 subjects in 5 styles, 40,000 sprites on 2026-12-29. It covers food, animals, people, monsters, tools, vehicles, buildings and interface icons. The author made them with an AI coding agent and releases them under CC0.

Checked by reading the repository, its index and one batch file per style. No sprite was put into a game for this page.

## Good for, bad for

| Good for | Bad for |
|---|---|
| Item icons, jam games, placeholders, web games | The main art of a finished game |
| Small props in one chosen style | Characters: each sprite has one loop, not walk, attack and hit |
| A quick look at an idea | Hundreds on screen while still drawn by code |

Outlines, light direction and timing differ from sprite to sprite. For playable characters use [lpc-character-generator](lpc-character-generator.md) or [generate2dsprite](generate2dsprite.md).

## Styles

| Key | Canvas in the sampled batch |
|---|---|
| `8bit` | About 19 to 22 px |
| `16bit` | About 65 to 75 px |
| `mono` | About 147 to 156 px, 1-bit colors |
| `hi` | About 153 to 172 px |
| `iso` | About 72 to 85 px |

Sizes are not on a 16 or 32 px grid. Read each canvas size and pad to a common cell. Do not scale to fit.

## Find and get a sprite

- **By hand:** the [web catalog](https://goemon-labs.github.io/pixel-grove/) searches in English and exports PNG, sprite sheet, GIF, SVG or JS, one at a time or as a ZIP. This is the easiest route.
- **By agent:** search [llms.txt](https://raw.githubusercontent.com/goemon-labs/pixel-grove/main/llms.txt), one line per subject. It is about 800 KB, so search it and do not load it whole. A line gives the key and the batch. The code is in `collection/<batch>-<style>.js`, 10 sprites per file.

Do not clone everything for a few sprites. The repository is about 300 MB. Read a file before running it.

## Bring it into a game

1. Choose **one** style and a short list. Show it to the user before exporting.
2. Bake to PNG while building the game. Drawing pixel by pixel on the CPU every frame does not scale, while a sheet draws in batches.
3. The exported sheet is a single row at 12 fps. At a size of 168 px and 72 frames it is 12,096 px wide, and doubled it passes the 16,384 px limit of many GPUs. Rearrange long loops into a grid with [pixel-art-atlas](pixel-art-atlas.md).
4. **Check the loop.** The export picks the longest cycle it finds in the code and stops at 72 frames. A sprite whose parts have different cycles, for example 32 and 48 frames, needs 96 to repeat cleanly and may jump at the seam. This was true for 5 of the 50 sampled sprites. Compare the last frame with the first, then pick another cut or another sprite.
5. Map every sprite to the game's palette with [image-to-pixel](image-to-pixel.md), and check outline and light direction side by side.
6. Start copies on different frames, as in [crowd-animation-offsets](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/crowd-animation-offsets.md).

For a web page or a tiny game with a few sprites, the function can stay as code: call it with a frame number and draw the canvas it returns.

## License

CC0 1.0: commercial use, no credit needed. A thank-you to [Goemon](https://x.com/Goemon_Tokyo) is still kind. CC0 covers the author's own rights only. With thousands of generated subjects, look at each chosen sprite and skip any that resembles a known character, logo or brand. Some stores ask about AI-made art, so note it with the asset.

## Check

- All chosen sprites share one style, one palette and one pixel size.
- Every loop repeats without a jump.
- No sheet is wider or taller than the target device allows.
- The asset list names source, key, style and CC0.
