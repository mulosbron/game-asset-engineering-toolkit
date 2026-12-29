# Pixel Purifier: Blurry Images to Real Pixels Inside Aseprite

[Pixel Purifier](https://exope-art.itch.io/pixel-purifier) by exope-art is an Aseprite extension that finds the pixel grid in a blurred, upscaled or JPG-damaged image and rebuilds it at its true size. The price is name your own, so it can be free. Facts here come from its itch.io page, read on 2026-12-29 at version 1.1. The extension has not been run for this guide.

## When to use it

| Situation | Tool |
|---|---|
| The agent works alone, in a script or a batch | [pixel-snapper](pixel-snapper.md) or [spritefusion-pixel-snapper](spritefusion-pixel-snapper.md) |
| The user has Aseprite and wants a live preview or a manual grid | Pixel Purifier |
| The grid is uneven or fractional and the scripts fail on it | Pixel Purifier |
| The source is a photo or smooth art with no hidden grid | [image-to-pixel](image-to-pixel.md) |

Start with the scripts. Offer the extension when their result is not good enough or the user prefers to work in Aseprite.

## Install on demand

1. Check that Aseprite 1.3 or newer is installed. Look in the usual install folders and Steam library, or ask. Aseprite is a paid program: if it is missing, say so and use the scripts. Do not buy it or fetch a copy from another site.
2. Check whether the extension is already there: **Edit > Preferences > Extensions**, or **Sprite > Pixel Purifier** in the menu.
3. If not, tell the user what it is, where it comes from and its size (about 50 kB), and wait for a clear yes. An extension is third-party code that runs inside Aseprite.
4. Ask the user to download the newest `.aseprite-extension` file from the itch.io page. The payment and download steps are theirs. If they allow it and your tools can do it, download it for them from that page only, at no charge unless they choose to pay.
5. Inspect the file before installing. It is a ZIP archive: unpack a copy into an empty temporary folder and read `package.json` and the Lua files. The page describes pure Lua that works offline, so stop and report if you find a binary, obfuscated code, `os.execute`, `io.popen` or a network call.
6. Install it by opening the file with Aseprite, or through **Edit > Preferences > Extensions > Add Extension**. Restart Aseprite if the menu entry does not appear.

If you cannot control the Aseprite window, give the user steps 4 and 6 as short instructions and continue when they confirm.

## Use it

1. Work on a copy and keep the original image.
2. Open the image and choose **Sprite > Pixel Purifier**.
3. Check the detected grid in the before and after preview. Set it by hand if lines cut through details.
4. Choose the palette: automatic, one of the 13 built in, or the project's own palette file. For a game with a fixed palette, always load that file.
5. Leave outline, jaggies cleanup, stray pixel removal and symmetry off at first. They can erase single-pixel details such as eyes, so turn them on one at a time.
6. Apply. One undo reverts everything.
7. Export PNG at x1 for the engine. The x2, x4 and x8 exports are for previews and store images.

It also handles a whole folder: PNG, JPG, BMP, WEBP and GIF in, `.aseprite` and PNG out. Test three different images before running the folder. The page describes a dialog and no command-line mode, so do not promise unattended runs.

## Check the result

```bash
python scripts/pixel_perfect.py inspect-assets "out/clean" --json
```

- One art pixel is one image pixel, with no soft edges or half-transparent pixels.
- Colors stay within the project palette.
- Eyes, weapon tips and outlines match the original at x4 zoom.
- Every frame of an animation has the same size and pivot.

Then continue with normals, strips and engine import as usual.

## Limits

- No license text is shown on the page. Link to it, and do not commit the extension file to this repository or a project.
- Version 1.0 had a preview problem on a 1366 by 768 screen. The author says version 1.1 fixes it.
- Cleaning an image gives no rights to it. Check the source art's license first.
