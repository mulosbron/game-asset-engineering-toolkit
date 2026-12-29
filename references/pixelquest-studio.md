# PixelQuest Studio: Small Editor for Game Boy Style RPGs

[PixelQuest Studio](https://github.com/belubruh123/PixelQuest-Studio) is a free editor and engine for small top-down pixel RPGs: maps, sprites, dialogs, items, monsters, cutscenes and music in one program. Scripts are visual blocks that can also be shown as JavaScript. MIT license, including its art, music and sample games.

Checked by reading its documentation and file list. Not built or run for this page. It was published on 2026-12-24 with no packaged releases, so save copies of projects.

## When to use it

- A first game, a school or family project, a jam, or a quick test of a story and a map.
- A person who wants to make the game themselves without code.
- A small RPG that must run on Windows, Mac, web and Android from one project.

**Use Godot instead** for a commercial game, art larger than 16 x 16 tiles as the base, network play, or systems that need many custom scripts. A project does not move to Godot or Unity: only pictures and MIDI songs come out.

## Set up, only after the user agrees

It needs [Rust](https://rustup.rs) and, on Windows, the C++ build tools. These are large installs, so say so first.

```sh
git clone https://github.com/belubruh123/PixelQuest-Studio.git
cd PixelQuest-Studio
cargo run --release
```

## Bring in our assets

| Asset | Rule |
|---|---|
| Tiles | 16 x 16 px. A sheet is cut into squares and repeated squares are skipped |
| Characters | 4 directions with 2 walking frames, or an 8-frame strip |
| Whole map picture | It is rebuilt from tiles, so draw it on an exact 16 px grid |
| Music | MIDI becomes editable notes. WAV, MP3, OGG and FLAC are kept as mono 22 kHz, up to 5 minutes |

Make sprites at final size with one palette ([image-to-pixel](image-to-pixel.md)) and check walking frames with [generate2dsprite-frames-and-clips](generate2dsprite-frames-and-clips.md).

## What an agent can do

A project is one JSON file ending in `.rpgproj`. Copy it before any edit, close it in the editor, and change it only in small steps. The command line helps to check the work:

```sh
cargo run -- --map-shot map.png winter Pinebell
cargo run -- --export site projects/MyGame.rpgproj out/MyGame.html
cargo run -- --selftest
```

The first saves a picture of a map from the named sample, the second builds a web page and the third tests the engine and its sample games, **not** your game. Play your own game from start to finish.

Android exports and the iPhone Xcode project still need the store accounts and signing of each platform.

## Check

- Every door leads somewhere and back, and every key item can be reached.
- Text fits its box in every language used.
- Saving, closing and loading works in the exported build, not only in the editor.
- Imported art has its own license noted. The MIT license covers only what comes with the program.
