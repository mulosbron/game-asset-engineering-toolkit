# Susuki: Sprite Stack Engine for Coding Agents

[Susuki](https://github.com/Baylel-Games/susuki) by Baylel Games is a pixel art game engine in Rust and WebGPU. Its worlds are made of [sprite stacks](sprite-stacking.md): flat slices that turn and tilt like 3D objects. There is no editor. Art, levels and games are code and text, so an agent can do all of it. MIT license, with one exception below. See the [demos](https://susuki.baylel.games/).

Checked by reading version 0.2.1's documentation. Not built or run for this page.

## When to use it

- **Good:** top-down or angled action, arcade driving, small atmospheric worlds, a jam made mostly by an agent, a desktop and browser game from one code base.
- **Bad:** first person, cameras near the ground, tall dense cities seen from the side, teams that need a visual editor, phones as the main target.
- **Already have a Godot or Unity game?** Stay there and use [sprite-stacking](sprite-stacking.md) with `scripts/sprite_stacker.py`. Moving to Susuki means writing the game in Rust.

The camera goes from straight down to almost a side view. The lower it gets, the more the layers show and the more there is to draw.

## Known limits

Its authors list these openly:

- The browser build was checked in Chrome and Edge on Windows. Safari, Firefox and a real phone were not tried.
- Speed was measured on one RTX 5080. Measure on the player's hardware before promising anything.
- See-through objects do not blend with each other, there is one ground tile layer, and only the 16 nearest lights shine.
- It is young, and the engine still changes between versions. Pin one version for a game.

## Set up, only after the user agrees

It needs Rust and a GPU. A plain clone is about 290 MB because of one rally game. Without it, about 20 MB:

```sh
git clone --filter=blob:none --no-checkout https://github.com/Baylel-Games/susuki
cd susuki
git sparse-checkout set --no-cone '*' '!examples/viraj/**'
git checkout main
cargo run --release --example lamplighter
```

The browser build also needs the wasm target, `wasm-bindgen-cli` and Node.js.

## Workflow for an agent

1. Read `AGENTS.md` in the clone first. It has the commands, the rules and how to start a new game.
2. Copy the nearest sample. `lamplighter` is the smallest, `field` has sword fighting, `rainstrike` is a brawler.
3. Build objects as slices in code. The [sprite-stack-object skill](https://github.com/andthattoo/sprite-stack-object-skill) (MIT) describes the format. Draw at final size and never scale art up.
4. Run with `--bench`. It opens no window, plays a scripted test and can save a picture with `--shot`. Without it, a window opens on the user's screen and waits.
5. Look at the pictures from several camera angles, not only at PASS.
6. Let a person play before calling movement, timing or sound good.

## Worth copying into any engine

- **Test without a window:** a scripted player, PASS or FAIL lines, and a picture of a chosen frame.
- **One pixel grid:** draw everything, light and menus included, into one small picture and enlarge it by whole numbers.
- **Depth from height:** a slice raised further is nearer, so the depth buffer sorts slices without a sorting step.
- **Share repeated scenery:** grass and trees that stand still are sent to the GPU once.

## License

MIT covers the code, art and music. The engine sounds of the rally sample come partly from CC BY 3.0 recordings, so keep their credits file with them.

## Check

- The object reads as solid at every angle the game allows.
- The frame time is measured in the busiest scene on the weakest target.
- The browser version shows a clear message when WebGPU is missing.
- Outlines do not show as lines inside the body when it turns.
