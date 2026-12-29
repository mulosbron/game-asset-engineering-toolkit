# OpenSprite: Video or Webcam Motion to 2D Sprite Sheets

[OpenSprite](https://github.com/selimagirel/OpenSprite) by Selim.py is a browser editor that puts a joint rig on a 2D character, takes motion from a video or webcam, and exports a transparent sprite sheet with a JSON atlas. The code is MIT. It is a sister project of [OpenGameKit](opengamekit.md).

Checked by reading its guide and credits. Not installed or run for this page.

## When to use it

| Sprite size | Advice |
|---|---|
| 64 to 128 px and larger | Good. Record once, use the motion on many characters, clean up some frames |
| 32 px | Mixed. Expect to repair most frames |
| 16 px | Do not use the output. Use its poses as a drawing guide and draw about 6 key frames by hand |

Turning small pixel parts leaves stray pixels and broken lines, which is why size decides.

Other tools here: [rigby2d](rigby2d.md) for rigging without video, [video2dsprite](video2dsprite.md) for turning generated video directly into frames, and [freemocap](freemocap.md) for 3D motion capture.

Its exported size presets run from 16 to 512 px. Video capture works for human shapes. The cat and fox have their own clips.

## Set up, only after the user agrees

It needs Node.js 22.12 or later. The first start downloads three model files, about 20 MB:

```sh
git clone https://github.com/selimagirel/OpenSprite.git
cd OpenSprite
npm ci
npm run dev
```

It has no command line or MCP for animation work, so a person does the editing in the browser. The agent prepares the character and checks the export. Images and video are processed on the user's machine, and projects are kept in that browser only. Clearing site data removes them, so export finished work.

## Workflow

1. **Character:** a front-facing picture with visible hands and feet and gaps between the limbs. Separate body layers give better joints than one flat picture.
2. **Video:** one person, still camera, clear outline, whole body in view. A plain background helps.
3. Pick a clear frame, correct the joints by hand, then extract. For drawn or odd subjects try optical flow only.
4. Set the final frame size **before** cleaning up.
5. Fix wrong joints, smooth jumps, trim the loop. A walk should start and end on the same foot.
6. Export at the game's frame rate. Repeated clips need fewer frames than the video had: 6 to 12 are enough for a walk.
7. Map the frames to the palette with [image-to-pixel](image-to-pixel.md) and remove stray pixels.

## License traps

- **The sample heroes Sky, Ruby and Onyx are artwork, not free characters.** OpenGameKit, by the same author, marks them as not redistributable, and the credits here grant no separate right. Use them to learn, not in a game.
- The preview stages were made with an image generator.
- MediaPipe and the background remover have their own terms. This matters when you host the editor, not for exported sheets.
- Record your own movement or use video you have the right to use. Do not take a performer's moves from a film or a stranger's clip.

## Check

- Feet do not slide while the character moves at game speed.
- Every frame has the same size and foot position.
- No stray pixels, blurred edges or colors outside the palette.
- The first and last frame join without a jump.
