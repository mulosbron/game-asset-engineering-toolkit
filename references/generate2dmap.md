# Generate 2D Map

Build the smallest scene bundle the request needs, in the game's art, camera, renderer and data conventions.
A background picture needs no game system; a playable map needs explicit geometry and data beyond a painting.

## Use when

- A playable map, level, room set, tilemap, terrain or prop kit, with collision and exits.
- A parallax background, a battle, title or story backdrop, or an HD-2D plate with lights and motion.
- Map data must be validated, previewed or exported to Tiled, Godot or LDtk.

## Do not use when

- Actors, items and attack FX: [generate2dsprite](generate2dsprite.md). Character motion from video: [video2dsprite](video2dsprite.md).
- Code-drawn tiles, layouts or parallax the user asked for: [codeart2d](codeart2d.md). Only an API or CLI call: [generate2dmedia](generate2dmedia.md).

## Capability check (once per session)

Run `python "<skill-dir>/scripts/media2d_forge_doctor.py" --host-tools <tools> --save <output>/doctor.json`, where `<tools>` lists the media tools in your own tool list (`image_gen`, `image_edit`, `image_to_video`) or `none`. Its `ROUTES` block shows which API keys are configured (yes or no), the local readiness and the resolved order. If `encoding.stdout` fails, set `PYTHONUTF8=1`.

## Art source

Image generation is the default for map art: terrain and tile sheets, prop kits, HD-2D plates, painted backgrounds and parallax layers. Map data (layout, collision, exits, spawns) is data you write and validate, not art. Record each asset's `art_source` (`api`, `host_image`, `existing`, or `code` only on request) and name the route in your reply. A route the user names explicitly wins.

1. **API**, when a key is configured: OpenAI (`OPENAI_API_KEY`), Google Gemini (`GEMINI_API_KEY`), xAI (`XAI_API_KEY`), BytePlus Seedream (`ARK_API_KEY`) or fal.ai (`FAL_KEY`), in the environment or the user config file ([route-media.md](generate2dmedia-route-media.md)). The configured key is the owner's consent, so there is no per-call question.
2. **Local**: your own image tool (Codex `image_gen`, Grok's native tool) when you have one, otherwise the user's signed-in Codex CLI, then Antigravity CLI, then Grok CLI.
3. **codeart2d** (autotiles, layouts, stylized parallax, ambient loops) only when the user explicitly asks for code-drawn art, or when `media2d_route_media.py` prints `no-route` (exit 3). Then say "code-drawn, no image model".

Every image goes through one command: `python "<skill-dir>/scripts/media2d_route_media.py" image --prompt-file <txt> --reference <png> --size 1536x1024 --out-dir <new>`; masked plate motion uses `media2d_route_media.py video`. Each prints one JSON line with `route`, `artifact`, `sha256` and `estimateUsd`. Existing art the user supplies is always welcome. Never claim a generation that did not happen; keep the prompt and contract and report a missing capability.

## Host notes

- **Codex:** `image_gen` is your own image tool; with no configured key use it and look at results with `view_image`. An image this session made that is not in the project: `python "<skill-dir>/scripts/media2d_cli_media.py" adopt --codex-thread <thread-id> --output-dir <new>`. codeart2d and generate2dmedia are explicit-only: open their SKILL.md when this one routes there.
- **Claude Code:** no built-in image generator: `media2d_route_media.py` takes the API or the local CLIs. Look at every PNG you make with Read (debug overlays, previews); run tools with Bash; `<skill-dir>` is `${CLAUDE_SKILL_DIR}`.
- **Grok:** its native image and video tools are your own tools; use their real schema.

## Commands

Run each tool as one line from the user's project root: `python "<skill-dir>/scripts/<tool>.py" ...`. `<skill-dir>` is the root folder of this toolkit, the one with `SKILL.md`; all scripts lie flat in `scripts/`. Keep inputs and outputs inside the project. Every tool writes a new `--output-dir` (or a new `--output` file): it refuses an existing one, stages beside it and publishes only after its checks (`--strict-qc` / `--strict` publish nothing on failure). Success prints one JSON line; errors print `error: ...` and exit 1 (nothing usable is published); usage errors exit 2; a result published for inspection with QA status `fail` exits 4. Needs Python 3.10+, numpy and Pillow (scipy recommended); ffmpeg 5.1+ for scene motion; node for the browser runtime. `--help` lists every flag. A host lists everything the skills made under a folder with `python "<skill-dir>/scripts/forge_index.py" scan <dir>` (one `forge.asset_index.v1` JSON line: masters, sprite sets (each action's chosen and accepted take, and the package and review status of the chosen take only), FX, plates, maps; `tools/forge-host.schema.json`).

## Plan before art

Record viewport and logical resolution, world extent, origin, camera and zoom, actor scale and footprint, routes, landmarks, interactions, exits and render order. Source pixels are not world units: measure returned sizes and declare uniform scale and anchors. Choose by behaviour ([map-strategies.md](generate2dmap-map-strategies.md); starting values per genre in [map-presets.md](generate2dmap-map-presets.md)):

- `scene_mode`: authored area, town or arena; terrain plus props and explicit geometry.
- `tile_mode` / `grid_mode`: repeated or editable terrain or cell rules; tiles plus layer data.
- `room_chunk_mode`: connected rooms from a shared kit with door sockets.
- `side_scroll_mode`: side-view scenery or a playable platform stage with movement geometry.
- `baked_scene_mode`: a complete battle, title or story picture, with optional hotspots or bounded motion.

Split objects only when interaction, depth, reuse, editing or motion needs it. Pixel art needs deliberate logical pixels and nearest scaling; HD-2D pairs pixel actors with painted plates and light.

## Pipeline

Block out navigation, make art and kit, place it, validate the data, preview, then export. A playable map is a `map_bundle.v2` ([layered-map-contract.md](generate2dmap-layered-map-contract.md)).

| Need | Route |
|---|---|
| Props from a sheet | `map2d_extract_prop_pack.py --input <sheet> --rows R --cols C --labels a,b --output-dir <new>` (`--grid-rounding nearest`, `--auto-boxes`, `--boxes-file <json> --keep-canvas`, `--world-scale 3/8`, `--suggest-footprint ellipse`); place by `anchor_px` ([prop-pack-contract.md](generate2dmap-prop-pack-contract.md)) |
| Terrain fills, overlays, iso or hex, Wang rows | `map2d_extract_terrain_tiles.py --strict-qc` (`--layer overlay`, `--shape iso-diamond`, `--wang NAME=A/B:MASKS`; `--edge-policy seamless` only for art meant to tile) |
| Platform caps and middles | `map2d_extract_platform_strip.py --strict-qc` ([side-scroll-scenes.md](generate2dmap-side-scroll-scenes.md)) |
| Code-drawn autotiles, only on request | codeart2d `codeart_autotile_build.py` (seam-proven tileset manifest), then the exporters |
| A code-drawn playable map, only on request | codeart2d `codeart_layout_build.py` (writes map_bundle.v2), then `map2d_map_nav.py check` and the exporters |
| Draw order, contact anchors, placement audit | `map2d_compose_layered_preview.py --base <png> --placements <json> --output <png> --report <json>`; with `--bundle <map_bundle.json> --debug-overlay --audit-out <json>` look at both |
| Validate a playable map | `map2d_map_bundle.py validate --bundle <b>` (`map2d_map_bundle.py hash` fills sha256), then `map2d_map_nav.py check --bundle <b> --output-dir <new>` (`--link` each neighbour); review `nav-debug.png`; `map2d_map_nav.py query` tests one spot or move |
| Walk the map, check every route | `map2d_build_scene_preview.py --bundle <b> --output-dir <new> --verify`; attach `scene-snapshot.json` ([scene-preview.md](generate2dmap-scene-preview.md)) |
| Export | `map2d_export_tiled.py export --bundle <b> --output-dir <new>` (`--embedded-variant` for Phaser); `map2d_export_godot.py --bundle <b> --output-dir <new>`; `map2d_export_ldtk.py --bundle <b> --output-dir <new>` ([engine-maps.md](generate2dmap-engine-maps.md)) |
| Room chunks; side-scroll grammar | `map2d_validate_chunks.py --chunks <json> --output-dir <new>`; `map2d_validate_layout.py --layout <json> --output-dir <new>` |
| Parallax | `map2d_validate_parallax.py --spec <plan> --report <qa.json>` (declare `camera.pivot` and the `aspects` you ship); code-drawn layers on request: codeart2d `codeart_parallax_build.py` ([parallax-backgrounds.md](generate2dmap-parallax-backgrounds.md)) |
| Fit a painting to the game size or floor | `map2d_conform_background.py conform --mode cover` or `--mode ground-fit`; subjects on every screen aspect: `map2d_conform_background.py validate-crops` |
| Hi-bit pixel-art plate (with hibit sprites) | paint the background flat and lineless (never ask the model for "pixel art"), then `map2d_hibit_plate.py plate --input <painting> --output-dir <new>`: 480x270 (x4 = 1920x1080), 14 colours, majority downsample, lone-pixel cleanup, a 3x3 paper-cut pass, `palette.json` and `shade-maps.json`; `--palette` shares one palette across a game's plates. Draw it nearest at whole zoom |
| HD-2D plate | [hd2d-plates.md](generate2dmap-hd2d-plates.md): plan `stage.json`, `map2d_scene_layout_guide.py`, generate with `guide.png` attached, then `map2d_validate_stage.py --stage <json> --output-dir <new>`; look at every `layout-*.png` |
| Lights, shadows, atmosphere | [hd2d-presentation.md](generate2dmap-hd2d-presentation.md): `map2d_extract_scene_lights.py extract --stage <json>`, curate `lights.json` |
| Night, lit or damaged variant of a plate | `map2d_edit_locality_check.py --before <master> --after <variant> --stage <json> --edit-box <box>`; regenerate on failure |
| Water, fire, mist or cloth on a still plate | [background-scenes.md](generate2dmap-background-scenes.md): `map2d_build_motion_mask.py --envelope-from <clip>`, `map2d_scene_motion.py build`, then `map2d_scene_motion.py qa` on the decoded file; code-drawn ripples or glow on request: codeart2d `codeart_ambient_bake.py` |
| Full-frame scene loop | generate2dsprite `sprite_assemble_frames.py` (`--static-regions`, `--loop-overlap K --ambient`) |
| Collision and paths in a web game | `tools/generate2dmap-map-runtime.mjs` (same rules as `map2d_map_nav.py`) |

## Acceptance

- A playable map is accepted only after `map2d_map_bundle.py validate` and `map2d_map_nav.py check` pass, and the `map2d_build_scene_preview.py` route check says `ok: true` for every route. map_nav proves reachability from data, not that collision matches the painted art.
- Compose with a representative actor at game scale; check spawn clearance, collider versus canopy, reciprocal portal arrivals, joins, repeat seams and camera coverage.
- With a plate the best stage status is `needs-visual-review`. Quote `map2d_scene_motion.py qa` numbers (decoded seam, frames, fps, keyint, bytes) before calling a loop seamless.
- Native alpha must keep purple; an RGB checkerboard is not transparency. Test devices before claiming mobile performance.
- Deliver originals and prompts with their provenance (route, model, `estimateUsd`), runtime assets and data, the preview and the checks run, with remaining limits.
- Report every WARN or FAIL check verbatim (id, value, threshold, files) from each published QA envelope; never say "all checks passed" when any published envelope has a warn.

## References

[map-strategies.md](generate2dmap-map-strategies.md), [map-presets.md](generate2dmap-map-presets.md), [layered-map-contract.md](generate2dmap-layered-map-contract.md), [prop-pack-contract.md](generate2dmap-prop-pack-contract.md), [side-scroll-scenes.md](generate2dmap-side-scroll-scenes.md), [parallax-backgrounds.md](generate2dmap-parallax-backgrounds.md), [background-scenes.md](generate2dmap-background-scenes.md), [hd2d-plates.md](generate2dmap-hd2d-plates.md), [hd2d-presentation.md](generate2dmap-hd2d-presentation.md), [scene-preview.md](generate2dmap-scene-preview.md), [engine-maps.md](generate2dmap-engine-maps.md); data contracts in `tools/forge-map.schema.json`.

## Module Files

Related references: [generate2dmap-background-scenes](generate2dmap-background-scenes.md), [generate2dmap-engine-maps](generate2dmap-engine-maps.md), [generate2dmap-hd2d-plates](generate2dmap-hd2d-plates.md), [generate2dmap-hd2d-presentation](generate2dmap-hd2d-presentation.md), [generate2dmap-layered-map-contract](generate2dmap-layered-map-contract.md), [generate2dmap-map-presets](generate2dmap-map-presets.md), [generate2dmap-map-strategies](generate2dmap-map-strategies.md), [generate2dmap-parallax-backgrounds](generate2dmap-parallax-backgrounds.md), [generate2dmap-prop-pack-contract](generate2dmap-prop-pack-contract.md), [generate2dmap-scene-preview](generate2dmap-scene-preview.md), [generate2dmap-side-scroll-scenes](generate2dmap-side-scroll-scenes.md).

Scripts: `scripts/forge_av.py`, `scripts/forge_core.py`, `scripts/forge_hibit.py`, `scripts/forge_index.py`, `scripts/forge_matte.py`, `scripts/forge_nav.py`, `scripts/forge_schema.py`, `scripts/map2d_build_motion_mask.py`, `scripts/map2d_build_scene_preview.py`, `scripts/map2d_compose_layered_preview.py`, `scripts/map2d_conform_background.py`, `scripts/map2d_edit_locality_check.py`, `scripts/map2d_export_godot.py`, `scripts/map2d_export_ldtk.py`, `scripts/map2d_export_tiled.py`, `scripts/map2d_extract_platform_strip.py`, `scripts/map2d_extract_prop_pack.py`, `scripts/map2d_extract_scene_lights.py`, `scripts/map2d_extract_terrain_tiles.py`, `scripts/map2d_hibit_plate.py`, `scripts/map2d_map_bundle.py`, `scripts/map2d_map_nav.py`, `scripts/map2d_scene_layout_guide.py`, `scripts/map2d_scene_motion.py`, `scripts/map2d_validate_chunks.py`, `scripts/map2d_validate_layout.py`, `scripts/map2d_validate_parallax.py`, `scripts/map2d_validate_stage.py`.

Templates and data: `tools/generate2dmap-map-runtime.mjs`, `tools/generate2dmap-openai.yaml`.
