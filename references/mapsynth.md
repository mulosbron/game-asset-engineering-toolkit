# MapSynth: Natural Materials Made by Code

[MapSynth](https://github.com/xirtus/mapsynth) (earlier name: Matsynth) by xirtus is a Rust library and command line tool. It simulates how bark, rock, soil and leaf litter form, and writes color, normal, roughness and height maps. No AI model and no photos. License: MPL 2.0.

Checked by reading its documentation on 2026-12-29. Not built or run for this page. Sizes and times below are the author's figures.

It is not the MatSynth dataset on Hugging Face, which is something else.

## When to use it

- Many versions of a natural ground, rock or bark that repeat without seams.
- A small download, or materials made when the game starts.
- Wood or brick that shows the right inside when it breaks.
- Ground that keeps ruts, footprints and puddles, in a Rust or WebGPU project.

Not for a bark or rock seen from an arm's length: the author says it still looks artificial there. For designed materials use [material-maker](material-maker.md). If one ordinary texture is enough, a free scan from [asset-sources](asset-sources.md) is quicker.

## Three ways to use it, simplest first

**1. Make texture files for any engine.** It needs Rust, installed only after the user agrees.

```sh
cargo run --release -- list
cargo run --release -- preset pine_bark --size 2048 --out out/
cargo run --release -- gen --out out/ --size 2048 --seed 7
```

There are 92 presets (22 barks, 35 rocks, 35 grounds), fitted to CC0 scans from Poly Haven. The files end in `_diff`, `_nor_gl`, `_rough` and `_disp`. The normal map is in OpenGL style: fine for Godot, Unity and three.js, but **flip green for Unreal**. Import only the color map as sRGB.

**2. Use it as a library** in a Rust game. The same seed gives the same material.

**3. Use its shaders** (WGSL, for WebGPU): 27 building materials computed from the point inside the piece, so no UVs are needed and a sawn plank shows its rings. They take values for burned, wet and worn. Six soils work the same way for trenches and heaps.

## Living ground

The game reports events such as a sliding tire, a boot, rain or digging. The library changes the soil and rebuilds only the touched 32-texel tiles. The idea also works elsewhere: keep a small map with depth, looseness and water, and redraw only the changed tiles.

## Tracing a scan

For paving with clear stones it stores outlines and grain instead of pixels: 85 KB instead of 28 MB for the author's example. It loses leaves and moss, and does not suit grass. The size counts for the download. Once baked, it uses as much graphics memory as any other texture.

## License

MPL 2.0 allows use in a game that is sold. If you change MapSynth's own files, publish those files under MPL 2.0. This includes its WGSL shader files. Your other code stays yours. We did not find a statement about generated textures, so ask the author if that matters for a contract.

## Check

- Tile it 4 x 4 and look for a visible repeat.
- Compare next to a scan, same light, at the real player distance.
- Texel density fits the neighboring materials.
- For startup generation, measure the time on the weakest target device.
