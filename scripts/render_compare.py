#!/usr/bin/env python3
"""
Measure a 3D render against a reference image and build one diagnosis sheet.

  compare  silhouette IoU, contour deviation, difference heatmap and zoomed crops
  sheet    before/after contact sheet for several camera angles

  python scripts/render_compare.py compare ref.png render.png --before last.png --out out/3d/compare
  python scripts/render_compare.py sheet --before a0.png a1.png --after b0.png b1.png --labels front side --out sheet.png

Needs NumPy and OpenCV (pip install opencv-python). Guide: references/render-compare.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GAP, BAR, CANVAS = 8, 26, 32


def load(path):
    """Read any image as BGRA uint8. Goes through a buffer so non-ASCII Windows paths work."""
    import cv2
    import numpy as np
    if not Path(path).is_file():
        raise SystemExit(f"error: no such file: {path}")
    img = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_UNCHANGED)
    if img is None:
        raise SystemExit(f"error: not a readable image: {path}")
    if img.dtype == np.uint16:
        img = (img // 257).astype(np.uint8)
    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGRA)
    elif img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    return img


def save(path, img):
    import cv2
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imencode(".png", img)[1].tofile(str(path))


def lab(bgr):
    import cv2
    import numpy as np
    return cv2.cvtColor(bgr.astype(np.float32) / 255.0, cv2.COLOR_BGR2Lab)


def silhouette(img, tolerance, name):
    """Alpha when the image has transparency, otherwise distance from the border color."""
    import numpy as np
    alpha = img[..., 3]
    if (alpha < 128).mean() > 0.001:
        mask = alpha >= 128
    else:
        px = lab(img[..., :3])
        border = np.concatenate([px[0], px[-1], px[:, 0], px[:, -1]])
        mask = np.linalg.norm(px - np.median(border, axis=0), axis=2) > tolerance
    if not mask.any() or mask.all():
        raise SystemExit(f"error: no subject found in {name}; use a transparent or plain background, or change --tolerance")
    return mask


def flatten(img, mask):
    """Put the subject on neutral gray so backgrounds never count as a difference."""
    out = img[..., :3].copy()
    out[~mask] = CANVAS
    return out


def bbox(mask):
    import numpy as np
    ys, xs = np.where(mask)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def iou(a, b):
    return float((a & b).sum() / max(1, (a | b).sum()))


def fit(img, mask, ref_mask):
    """Uniform scale and shift: match subject height, bottom edge and horizontal center."""
    import cv2
    import numpy as np
    rx0, ry0, rx1, ry1 = bbox(ref_mask)
    x0, y0, x1, y1 = bbox(mask)
    s = (ry1 - ry0) / (y1 - y0)
    half = (s - 1) / 2  # box edges are pixel edges, warpAffine works on pixel centers
    m = np.float32([[s, 0, (rx0 + rx1) / 2 - s * (x0 + x1) / 2 + half], [0, s, ry1 - s * y1 + half]])
    size = (ref_mask.shape[1], ref_mask.shape[0])
    color = cv2.warpAffine(img, m, size, flags=cv2.INTER_LINEAR, borderValue=(CANVAS,) * 3)
    moved = cv2.warpAffine(mask.astype(np.uint8), m, size, flags=cv2.INTER_NEAREST) > 0
    return color, moved


def contour_deviation(a, b):
    """Symmetric outline distance as a percentage of reference height: mean and 95th percentile."""
    import cv2
    import numpy as np

    def edge(mask):
        padded = np.pad(mask.astype(np.uint8), 1)
        return (padded - cv2.erode(padded, np.ones((3, 3), np.uint8))) > 0

    ea, eb = edge(a), edge(b)
    da = cv2.distanceTransform((~ea).astype(np.uint8), cv2.DIST_L2, 5)
    db = cv2.distanceTransform((~eb).astype(np.uint8), cv2.DIST_L2, 5)
    d = np.concatenate([db[ea], da[eb]])
    _, y0, _, y1 = bbox(a)
    return float(d.mean() * 100 / (y1 - y0)), float(np.percentile(d, 95) * 100 / (y1 - y0))


def measure(ref_mask, img, mask):
    _, fitted = fit(img, mask, ref_mask)
    mean, p95 = contour_deviation(ref_mask, mask)
    return {"iou": round(iou(ref_mask, mask), 4), "iou_fitted": round(iou(ref_mask, fitted), 4),
            "contour_mean_pct": round(mean, 3), "contour_p95_pct": round(p95, 3)}


def difference(ref, ref_mask, img, mask):
    """0..1 map: Lab distance where both have the subject, 1 where only one does."""
    import cv2
    import numpy as np
    d = np.clip(np.linalg.norm(lab(ref) - lab(img), axis=2) / 60.0, 0, 1)
    d[~(ref_mask | mask)] = 0
    d[ref_mask ^ mask] = 1
    k = max(3, min(d.shape) // 100 | 1)
    return cv2.GaussianBlur(d.astype(np.float32), (k, k), 0)


def regions(diff, count):
    """Largest connected areas of strong difference, as x, y, w, h and summed strength."""
    import cv2
    import numpy as np
    hot = (diff > 0.35).astype(np.uint8)
    k = max(3, min(diff.shape) // 60 | 1)
    hot = cv2.morphologyEx(hot, cv2.MORPH_CLOSE, np.ones((k, k), np.uint8))
    n, labels, stats, _ = cv2.connectedComponentsWithStats(hot)
    if n < 2:
        return []
    strength = np.bincount(labels.ravel(), weights=diff.ravel(), minlength=n)
    order = [i for i in np.argsort(-strength) if i != 0 and stats[i][4] >= diff.size * 0.00005]
    return [{"box": [int(v) for v in stats[i][:4]], "strength": round(float(strength[i]), 1)} for i in order[:count]]


def tile(img, w, h, label):
    """Letterbox an image into a labelled cell."""
    import cv2
    import numpy as np
    s = min(w / img.shape[1], h / img.shape[0])
    size = (max(1, round(img.shape[1] * s)), max(1, round(img.shape[0] * s)))
    small = cv2.resize(img, size, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    cell = np.full((h + BAR, w, 3), CANVAS, np.uint8)
    y, x = BAR + (h - size[1]) // 2, (w - size[0]) // 2
    cell[y:y + size[1], x:x + size[0]] = small
    cv2.putText(cell, label, (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (235, 235, 235), 1, cv2.LINE_AA)
    return cell


def grid(rows):
    import numpy as np
    width = max(sum(c.shape[1] + GAP for c in r) for r in rows)
    out = []
    for r in rows:
        line = np.zeros((r[0].shape[0] + GAP, width, 3), np.uint8)
        x = 0
        for c in r:
            line[:c.shape[0], x:x + c.shape[1]] = c
            x += c.shape[1] + GAP
        out.append(line)
    return np.concatenate(out)


def crop(img, box):
    """Region plus context, at least an eighth of the image on each side."""
    h, w = img.shape[:2]
    x, y, bw, bh = box
    side = max(int(max(bw, bh) * 1.5), min(h, w) // 8)
    cx, cy = x + bw // 2, y + bh // 2
    x0, y0 = max(0, cx - side // 2), max(0, cy - side // 2)
    return img[y0:min(h, y0 + side), x0:min(w, x0 + side)]


def prepare(path, shape, tolerance):
    import cv2
    img = load(path)
    if shape and img.shape[:2] != shape:
        if abs(img.shape[1] / img.shape[0] - shape[1] / shape[0]) > 0.01:
            raise SystemExit(f"error: {path} has a different aspect ratio than the reference; render at the same framing")
        img = cv2.resize(img, (shape[1], shape[0]), interpolation=cv2.INTER_AREA)
    mask = silhouette(img, tolerance, path)
    return flatten(img, mask), mask


def cmd_compare(a):
    import cv2
    import numpy as np
    ref, ref_mask = prepare(a.reference, None, a.tolerance)
    img, mask = prepare(a.render, ref.shape[:2], a.tolerance)
    report = {"reference": str(a.reference), "render": str(a.render), "current": measure(ref_mask, img, mask)}
    before = None
    if a.before:
        before, before_mask = prepare(a.before, ref.shape[:2], a.tolerance)
        report["before"] = measure(ref_mask, before, before_mask)
        report["iou_change"] = round(report["current"]["iou"] - report["before"]["iou"], 4)
        if a.align == "fit":
            before, _ = fit(before, before_mask, ref_mask)
    if a.align == "fit":
        img, mask = fit(img, mask, ref_mask)

    diff = difference(ref, ref_mask, img, mask)
    report["align"] = a.align
    report["regions"] = regions(diff, a.crops)

    overlay = np.full_like(ref, CANVAS)
    overlay[ref_mask & mask] = (150, 150, 150)
    overlay[ref_mask & ~mask] = (60, 60, 230)
    overlay[~ref_mask & mask] = (230, 140, 40)
    heat = cv2.applyColorMap((diff * 255).astype(np.uint8), cv2.COLORMAP_TURBO)
    heat[~(ref_mask | mask)] = CANVAS
    for i, r in enumerate(report["regions"], 1):
        x, y, w, h = r["box"]
        cv2.rectangle(heat, (x, y), (x + w, y + h), (255, 255, 255), max(1, min(diff.shape) // 400))
        cv2.putText(heat, str(i), (x + 3, y + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

    c = a.cell
    now = report["current"]
    rows = [[tile(ref, c, c, "reference"), tile(img, c, c, "render"),
             tile(overlay, c, c, f"IoU {now['iou']:.3f}  red=missing blue=extra"), tile(heat, c, c, "difference")]]
    for i, r in enumerate(report["regions"], 1):
        cells = [tile(crop(ref, r["box"]), c, c, f"region {i}: reference")]
        if before is not None:
            cells.append(tile(crop(before, r["box"]), c, c, f"region {i}: before"))
        cells.append(tile(crop(img, r["box"]), c, c, f"region {i}: render"))
        cells.append(tile(crop(heat, r["box"]), c, c, f"region {i}: difference"))
        rows.append(cells)

    out = Path(a.out)
    save(out / "diagnosis.png", grid(rows))
    (out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"sheet: {out / 'diagnosis.png'}")
    failed = a.min_iou is not None and now["iou"] < a.min_iou
    if failed:
        print(f"FAIL: IoU {now['iou']} is below {a.min_iou}")
    if report.get("iou_change", 0) < -a.max_drop:
        print(f"FAIL: IoU dropped by {-report['iou_change']}")
        failed = True
    return 1 if failed else 0


def cmd_sheet(a):
    if a.before and len(a.before) != len(a.after):
        raise SystemExit("error: --before and --after need the same number of images, in the same angle order")
    labels = a.labels or [f"angle {i + 1}" for i in range(len(a.after))]
    if len(labels) != len(a.after):
        raise SystemExit("error: give one label per angle")

    def row(paths, name):
        cells = []
        for path, label in zip(paths, labels):
            img = load(path)
            rgb, alpha = img[..., :3].astype(float), img[..., 3:] / 255.0
            cells.append(tile((rgb * alpha + CANVAS * (1 - alpha)).astype("uint8"), a.cell, a.cell, f"{label}: {name}"))
        return cells

    rows = ([row(a.before, "before")] if a.before else []) + [row(a.after, "after")]
    save(a.out, grid(rows))
    print(f"sheet: {a.out}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("compare", help="measure one render against its reference")
    p.add_argument("reference")
    p.add_argument("render")
    p.add_argument("--before", help="render from the previous round, same camera")
    p.add_argument("--out", default="out/3d/compare", help="output folder (default: %(default)s)")
    p.add_argument("--align", choices=("none", "fit"), default="none",
                   help="fit scales and shifts the render onto the reference in the sheet; use it only when the camera cannot be matched")
    p.add_argument("--tolerance", type=float, default=12, help="Lab distance from the background color (default: %(default)s)")
    p.add_argument("--crops", type=int, default=3, help="zoomed problem regions (default: %(default)s)")
    p.add_argument("--cell", type=int, default=360, help="sheet cell size in pixels (default: %(default)s)")
    p.add_argument("--min-iou", type=float, help="exit 1 below this silhouette IoU")
    p.add_argument("--max-drop", type=float, default=0.005, help="with --before, exit 1 when IoU drops more than this (default: %(default)s)")
    p.set_defaults(func=cmd_compare)
    p = sub.add_parser("sheet", help="combine several angles into one before/after image")
    p.add_argument("--before", nargs="+", default=[])
    p.add_argument("--after", nargs="+", required=True)
    p.add_argument("--labels", nargs="+")
    p.add_argument("--cell", type=int, default=360)
    p.add_argument("--out", default="out/3d/compare/angles.png")
    p.set_defaults(func=cmd_sheet)
    a = ap.parse_args(argv)
    try:
        import cv2  # noqa: F401
        import numpy  # noqa: F401
    except ImportError as exc:
        raise SystemExit(f"error: {exc.name} is missing; run: pip install opencv-python numpy")
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
