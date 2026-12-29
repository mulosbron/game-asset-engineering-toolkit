# Dotta Experiments: Real 3D Objects Drawn as Pixel Art

[dotta-experiments](https://github.com/aimrdy/dotta-experiments) by dotta is a Claude Code skill that builds one 3D object, such as a sword, gun or jet, and draws it in the browser as sharp, detailed pixel art. It uses Three.js with WebGPU and comes with a katana, a pistol in 80 parts and a jet in flight. MIT license.

Checked by reading its instructions, scripts and engine notes. Not installed or run for this page.

## When to use it

- A weapon or item viewer, a menu or shop picture, a title screen, a web showcase.
- Learning how to keep pixels sharp while a 3D object turns.

It is **not** an asset exporter. The look lives in its own shaders and layers, so an object does not become a GLB for Godot or Unity. For a model use [blender-kiln](blender-kiln.md) or [glb-forge](glb-forge.md). For 2D sprites with depth in a 3D world see [hd2d-billboards](hd2d-billboards.md).

## Set up, only after the user agrees

It needs Node.js 20.19 or later and Chrome or Edge with WebGPU. Put the skill folder from the clone (it holds `SKILL.md`) where the user's agent keeps skills, preferably for one project. The skill then creates a project, runs `npm install` and starts a local page on port 5210.

Two parts to leave out unless asked for:

- **The desktop app** needs Rust. It builds an `.exe` and puts it on the user's desktop by default.
- **The extra jet voices and sounds** can call the ElevenLabs service with the user's own key, which costs credits. The included sounds work without it.

## How its agent works

1. Start from the nearest finished object: the katana for blades and shafts, the pistol for moving parts, the jet for things that fly.
2. Decide in one sentence: one main material, one living or moving detail, one leading color.
3. Build from real separate parts, since outlines are drawn between parts.
4. Look from the side, back, near and far after every change. It has a picture tool for this.
5. Write what the user liked and rejected into the project's taste notes, and read them before the next object.

Points 2, 4 and 5 are good habits for any asset work here.

## Ideas worth using without it

These come from its engine notes, in our own words:

- **Tone, not color.** The material writes brightness, a color ramp and a part number. A later pass picks one of seven hand-chosen tones and draws outlines where the part number or depth changes.
- **Choppy is often not low FPS.** An object that drifts slowly in whole pixels moves only a few times a second. Draw it on the pixel grid, then shift the finished picture by the leftover fraction.
- **Sharp while turning.** When the player drags or zooms, round that shift to whole screen pixels.
- **Do not blend with the previous frame.** It smears pixel art.
- **Leave steel in the middle tones** at rest, or a moving glint has nothing to stand out against.

For the shader side see [pixel-postfx](pixel-postfx.md).

## Check

- Sharp pixels at rest, while turning and while zooming.
- The outline does not flicker during a slow turn.
- It works, or shows a clear message, in a browser without WebGPU.
- The MIT notice stays with any code taken from it, and the new object is not a copy of the author's three.
