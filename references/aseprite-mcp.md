# aseprite-mcp: Let the Agent Work on Aseprite Files

[aseprite-mcp](https://github.com/diivi/aseprite-mcp) by diivi gives an agent 145 tools for Aseprite: drawing, layers, frames, palettes, tilemaps, checks and export. MIT license.

Checked by reading its documentation on 2026-12-29. Not installed or run for this page.

## When to use it

- The project keeps its art as `.aseprite` files that a person will edit further.
- Repairs and repeated work: clean a palette, add outlines, name animations, export sheets.

For a free editor see [pixelorama](pixelorama.md). For large original pictures an image generator or a person is better than drawing pixel by pixel.

## Know first

- The user needs their **own copy of Aseprite**, which is a paid program.
- It needs Python 3.13 and uv. Its page explains the client setup. Install after the user agrees.
- It works on **saved files, not on the open window**. Save in Aseprite first and open the file again afterward.
- One tool runs free Lua code. Read such code before running it, like any script.
- Paths must be absolute. Frames count from 1, pixels from 0.

## Work loop

1. Make a snapshot, a tool the server offers. Snapshots are never cleaned up by themselves.
2. Send related steps as one batch. If one step is wrong, nothing is changed.
3. Look at the result large and at real size.
4. For animation, use the onion skin picture and the comparison between frames.
5. Export to a new folder with names the game already uses.

Give the agent rows of letters with a color list for small shapes. That is more reliable than single points.

## Check

- Only the planned colors are in the file.
- The feet stay on the same line in all frames.
- Tags, frame times and layers are complete after opening in Aseprite.
- The exported sheet plays correctly in the engine.
