> Part of the [pixel-perfect](pixel-perfect.md) module. Its scripts are in `scripts/`; engine templates, presets and prompts are the `tools/pixel-perfect-*` files.
# Pixel Art Asset Audit

Measure the effective pixel size of sprite, tile, and UI image assets before adding them to a pixel art game so every asset shares a single pixel grid (Rule 4 and Rule 8).

## When to Use

- Before importing new sprites, tilesets, or UI assets into a project.
- When some sprites look twice as chunky or "pasted on" compared to surrounding tiles.
- When auditing an existing `assets/` or `sprites/` folder for mixed pixel sizes.

## Steps

1. Run the bundled scanner against a single image or an entire asset directory:

```bash
python3 scripts/pixel_size_checker.py path/to/sprites/
```

Add `--json` for machine-readable output or `--expected 1` to fail with a non-zero exit code if any file deviates from native 1x art.

2. Interpret the reported `pixel_size` for each file:

- `1`: Native 1x pixel art (or an asset without a clean uniform grid).
- `2`, `3`, `4`, ...: The image was upscaled by that integer factor using nearest-neighbor scaling. Downscaling by that exact factor restores native 1x art.

3. Handle mixed sizes safely:

- Never resize assets silently.
- List every offending file with its image dimensions and detected `pixel_size`, and ask the user for confirmation before downscaling or modifying any art file.

4. Check for AI-generated or non-grid art:

- If a sprite visually has large chunky pixels compared to a 1x reference tile, yet `pixel_size_checker.py` reports `1`, the image does not sit on a clean integer pixel grid (common in AI-generated or fractionally scaled art).
- Flag the file to the user for manual cleanup or grid reconstruction instead of resizing it blindly.

## Gotchas

- `pixel_size()` computes the greatest common divisor (GCD) of all horizontal and vertical runs of identical RGBA pixels. A single stray 1-pixel anti-aliased edge or fractional 1.5x scale drops the GCD to `1`.
- Always visually compare suspicious `pixel_size == 1` sprites side-by-side against a known 1x tile in the engine.
