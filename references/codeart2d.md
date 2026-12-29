# Code Art 2D

You write the art as text (PixelSpec JSON, portable SVG, rig, FX, material, layout or parallax
specs); the scripts render, check and package it. No image model is involved. It is a declared art
source (`art_source: "code"`), not a placeholder.

## Use when

- The user explicitly asks for code-drawn art: a PixelSpec or SVG sprite, palette variants drawn in code, a code rig, code FX, a seam-proven autotile set, a code-made layout, stylized parallax or ambient loops.
- `media2d_route_media.py` prints `no-route` (exit 3): no API key is configured and no local image or video route exists. Say so, and offer to add a key or a CLI as well.
- Pose and layout guides that help an image model (support material, not final art).

## Do not use when

- Any art request while an image or video route exists and the user did not ask for code art: [generate2dsprite](generate2dsprite.md), [generate2dmap](generate2dmap.md) or [video2dsprite](video2dsprite.md) generate it.
- Painterly, organic or identity-rich art, likenesses, portraits, HD-2D plates or textured terrain; realistic fire, smoke or water.
- Never trace licensed characters into specs.

## Capability check (once per session)

Run `python "<skill-dir>/scripts/media2d_route_media.py" resolve --kind image` (or `--kind video`): when it names a route, the image or video skill takes the request unless the user asked for code art. `media2d_forge_doctor.py` in the same folder shows the full picture. If `encoding.stdout` fails, set `PYTHONUTF8=1`. For SVG work also run `codeart_svg_render.py doctor --report <new.json>` once per machine.

## Art source

This reference is the explicit-only last resort of the route order: the API when a key is configured, then the local image tools, then code art, only when the user asks for it or no route exists. Never substitute it silently for generated art. Before you draw, check what code art can and cannot draw well in [style-envelope.md](codeart2d-style-envelope.md) (its table describes strengths, not the route order), and tell the user when a request needs an image model. Disclose every result: "code-drawn, no image model" (`codeart-meta.json` records `"art_source": "code"`); never present it as image-model output.

## Host notes

- **Codex:** this reference is explicit-only; `image_gen` and `media2d_route_media.py` make the art unless the user asks for code art. Look at review sheets with `view_image`.
- **Claude Code:** use it only on request or after `no-route`. Look at every `preview-*.png` and `review/*.png` with Read before you report; run tools with Bash; `<skill-dir>` is `${CLAUDE_SKILL_DIR}`.
- **Grok:** runs the same Python tools; its native image tools make the art unless the user asks for code art.

## Commands

Run each tool as one line from the user's project root: `python "<skill-dir>/scripts/<tool>.py" ...`. `<skill-dir>` is the root folder of this toolkit, the one with `SKILL.md`; all scripts lie flat in `scripts/` (`--build-clips` calls `<skill-dir>/scripts/sprite_build_animation_clips.py`). Keep specs and outputs inside the project. Every tool writes a new `--output-dir`: it refuses an existing one and publishes only a complete result; with `--strict-qc` a failed check publishes nothing (exit 1). Success prints one JSON line; errors print `error: ...` and exit 1 (nothing usable is published); usage errors exit 2; a result published for inspection with QA status `fail` exits 4. Examples to copy: `examples/`.

Dependencies: numpy and Pillow for everything; PixelSpec rendering and `codeart_pixel_qa.py` need nothing else. SVG art also needs one rasterizer: resvg-py (`python -m pip install "resvg-py>=0.5,<0.6"`, preferred), the resvg-js CLI on PATH, or Chrome/Edge (set `CHROME_PATH`) ([rasterizers.md](codeart2d-rasterizers.md)). Never PyMuPDF, skia-python or cairosvg: they silently ignore crispEdges, `<style>`, clipPath or gradients. `codeart2d-fx_verify.mjs` needs node.

## Hello sprite

1. Write `gem.pixelspec.json` (the "Hello sprite" block in [pixelspec.md](codeart2d-pixelspec.md)).
2. `python "<skill-dir>/scripts/codeart_render_pixelspec.py" --spec gem.pixelspec.json --output-dir out/gem-v1 --preview-scale 8 --strict-qc`
3. Open `out/gem-v1/preview-x8.png`; the frames are in `out/gem-v1/<variant>/frames/`.
4. Tell the user it is code-drawn (no image model).

## Pipeline

| Need | Route |
|---|---|
| Pixel character, prop or FX with palette variants | PixelSpec ([pixelspec.md](codeart2d-pixelspec.md)), then `codeart_render_pixelspec.py --spec <spec> --output-dir <new> --build-clips --strict-qc`; review with `codeart_pixel_qa.py` |
| Flat vector character, prop, UI or icon set | portable SVG with palette classes ([svg-profile.md](codeart2d-svg-profile.md)), then `codeart_svg_render.py render --svg <svg> --palette <palette.json> --output-dir <new> --zoom N` |
| Crisp pixel art drawn with SVG shapes | `codeart_svg_render.py render --crisp --zoom N --strict-qc` |
| Check an SVG before rendering | `codeart_svg_render.py lint --svg <svg> --profile portable` (add `--compile --palette <p>`) |
| Small character that walks, idles or attacks with planted feet | rig SVG plus a `rig_anim.v1` file ([rig-animation.md](codeart2d-rig-animation.md)), then `codeart_rig_animate.py --rig <svg> --anim <json> --output-dir <new> --build-clips --strict-qc`; look at `review/*.png` |
| Slash, sparks, impact ring, hit flash, dust, projectile | `fx.v1` spec ([fx-language.md](codeart2d-fx-language.md)), then `codeart_fx_build.py --spec <json> --output-dir <new> --build-clips --export-runtime`; baked frames for pixel games, `fx-runtime.mjs` for gameplay-timed FX ([fx-runtime-contract.md](codeart2d-fx-runtime-contract.md)) |
| Check an fx.v1 runtime | `node "<skill-dir>/tools/codeart2d-fx_verify.mjs" <module.mjs> --report <file>` |
| Terrain transitions, roads meeting water, paths over ground, walls and ledges | material spec, then `codeart_autotile_build.py --material-spec <json> --output-dir <new> --strict-qc` (Wang-16, three materials, blob-47, bevel; [tiles-and-maps.md](codeart2d-tiles-and-maps.md)) |
| An image-tool texture inside exact tile masks | `codeart_autotile_build.py --material-texture NAME=PATH --quantize-textures` (one tile that wraps) |
| Playable top-down map: roads, props, exits, collision, reachability | `codeart_layout_build.py --spec <layout.json> --output-dir <new> --preview --strict-qc` (`--tiles <tileset manifest>` for real tiles); open `debug.png` ([layouts-and-parallax.md](codeart2d-layouts-and-parallax.md)) |
| Stylized parallax background | `codeart_parallax_build.py --spec <parallax.json> --output-dir <new> --validate --sweep-frames 49`; review `sweep-sheet.png` |
| Ambient motion on a static plate | `codeart_ambient_bake.py --plate <png> --spec <effects.json> --output-dir <new> --preview --strict-qc`; encode with generate2dmap `map2d_scene_motion.py` |
| QA any pixel frames | `codeart_pixel_qa.py --input "<glob>" --palette <palette, spec or codeart-meta.json> --review <new.png> --onion --strict --report <new.json>` |

Hand-offs: clips go to generate2dsprite `sprite_export_engine.py` (never `generate2dsprite.py process`); a layout's `map_bundle.v2` goes to generate2dmap `map2d_map_bundle.py validate`, `map2d_map_nav.py check` and `map2d_export_tiled.py` / `map2d_export_godot.py` / `map2d_export_ldtk.py`.

## Rules

- SVG (portable profile, enforced by lint): root width and height equal an integer viewBox (1 unit = 1 logical pixel); colours via `class="c-NAME"`; bones rotate with `transform="rotate(a cx cy)"`; no `<text>`, `<image>`, feTurbulence, feDisplacementMap or mix-blend-mode; pixel art adds `shape-rendering="crispEdges"` and no gradients, masks, filters or opacity.
- Tilesets are seam-proven before they are published: tiles assembled from the atlas are compared pixel for pixel with an independent global render over every adjacency the set allows. `--strict-qc` never passes without that proof.
- Fold empty FX tail frames before building clips; the builder refuses fully transparent frames.
- Side-view walk and run cycles: give the near and far legs a clear value contrast (the far leg two or more shades darker, never two darks that read alike) and keep the arms or forelegs visible (not hidden under a scarf, cape or bag). `codeart_render_pixelspec.py` warns `half_cycle_duplicates` when frame i and i+n/2 of a walk/run clip share a silhouette (IoU >= 0.95); fix the legs, or pass `--allow-duplicate-half-cycle` only after the review sheet shows the stride reads.
- generate2dsprite `sprite_sheet_qc.py frames` on code-drawn frames (`art_source=code`): `identity_residual` and `torso_drift` are advisory, since the head and root are fixed in code; judge them by eye, and treat `near_duplicates` and `leg_alternation` as real.

## Acceptance

Look at the preview and review sheets at game size and 1x before reporting ([style-envelope.md](codeart2d-style-envelope.md) has the review loop). Quote the QA status and failed checks from the JSON summary.
Report every WARN or FAIL check verbatim (id, value, threshold, files) from each published QA envelope; never say "all checks passed" when any published envelope has a warn. Deliver specs, rendered frames or tiles, clips or bundles, `codeart-meta.json` and the disclosure line. Data contracts: `tools/forge-codeart.schema.json`.

## Module Files

Related references: [codeart2d-fx-language](codeart2d-fx-language.md), [codeart2d-fx-runtime-contract](codeart2d-fx-runtime-contract.md), [codeart2d-layouts-and-parallax](codeart2d-layouts-and-parallax.md), [codeart2d-pixelspec](codeart2d-pixelspec.md), [codeart2d-rasterizers](codeart2d-rasterizers.md), [codeart2d-rig-animation](codeart2d-rig-animation.md), [codeart2d-style-envelope](codeart2d-style-envelope.md), [codeart2d-svg-profile](codeart2d-svg-profile.md), [codeart2d-tiles-and-maps](codeart2d-tiles-and-maps.md).

Scripts: `scripts/codeart_ambient_bake.py`, `scripts/codeart_autotile_build.py`, `scripts/codeart_core.py`, `scripts/codeart_fx_build.py`, `scripts/codeart_layout_build.py`, `scripts/codeart_parallax_build.py`, `scripts/codeart_pixel_qa.py`, `scripts/codeart_render_pixelspec.py`, `scripts/codeart_rig_animate.py`, `scripts/codeart_svg_render.py`, `scripts/forge_core.py`, `scripts/forge_nav.py`, `scripts/forge_schema.py`.

Templates and data: `tools/codeart2d-dirt-path.material.json`, `tools/codeart2d-fx-template.mjs`, `tools/codeart2d-fx_verify.mjs`, `tools/codeart2d-hero.anim.json`, `tools/codeart2d-hero.rig.svg`, `tools/codeart2d-meadow-layout.json`, `tools/codeart2d-openai.yaml`, `tools/codeart2d-palette.json`, `tools/codeart2d-parallax-gen.json`, `tools/codeart2d-plate-effects.json`, `tools/codeart2d-potion-icons.svg`, `tools/codeart2d-slash.fx.json`, `tools/codeart2d-slime.pixelspec.json`, `tools/codeart2d-walker16x24.pixelspec.json`, `tools/codeart2d-water-grass.material.json`.
