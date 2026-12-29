# Visual Novels: Choose Ren'Py, WebGAL or Dialogic

Use this for a game that is mostly portraits, text and choices, or for dialog scenes inside another game.

Checked by reading documentation and license files. None was run for this page.

| | [Ren'Py](https://github.com/renpy/renpy) | [WebGAL](https://github.com/OpenWebGAL/WebGAL) | [Dialogic](dialogic.md) |
|---|---|---|---|
| Best for | A full visual novel to sell | A story shared as a web link | Dialog inside a Godot game |
| Script | Own language plus Python | Simple text script, or a visual editor | Timelines in the Godot editor |
| Runs on | Windows, Mac, Linux, Android, iOS, web | Web, and desktop through its editor | Everything Godot exports to |
| Documentation | English | Mostly Chinese, some translations | English |
| License | Mostly MIT, parts LGPL | MPL 2.0 | MIT |

**Short answer:** Ren'Py for a novel, Dialogic when the player also walks or fights, WebGAL when a browser link matters most. When only the text and choices are needed, see [ink-stories](ink-stories.md).

## What the licenses ask

- **Ren'Py:** games can be sold. Parts are LGPL, so ship the engine files as Ren'Py's own build makes them and keep their license notices. Script and interface files of a new project are CC0, so your story stays yours.
- **WebGAL:** games can be sold. If you change WebGAL's own source files, publish those changed files under MPL 2.0. Your script, art and music are not affected.
- **Dialogic:** keep the MIT notice.

Art, music, fonts and voices need their own check in every engine.

## Workflow for an agent

1. Write the route map first: scenes, choices, variables and endings. Every choice changes something the player can notice later.
2. Make one scene complete, with portrait, expression change, sound, choice and save, before writing the rest.
3. Fix names early: `hero_happy`, `bg_school_evening`. Keep every portrait of a character at the same size, eye height and foot position.
4. Keep text out of code, one ID per line, so it can be translated and voiced. For Japanese voices see [sound-and-voice-generators](sound-and-voice-generators.md).
5. Test all routes by script. In Ren'Py, run its lint check before each build.

## Check

- Each ending can be reached, and no choice leads nowhere.
- Skip, rollback, auto mode, save and load work in the middle of a choice.
- The longest line fits the box in every language and at the largest text size.
- The credits list engine, fonts, music, voices and art.
