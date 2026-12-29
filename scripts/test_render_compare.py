"""Tests for render_compare.py on drawn shapes with known answers."""
import json
import sys
from pathlib import Path

import pytest

cv2 = pytest.importorskip("cv2")
np = pytest.importorskip("numpy")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_compare as rc  # noqa: E402


def draw(path, x=100, y=50, w=100, h=200, dent=False, alpha=True, spot=False):
    img = np.zeros((300, 300, 4), np.uint8)
    img[:] = (0, 0, 0, 0) if alpha else (255, 255, 255, 255)
    img[y:y + h, x:x + w] = (90, 120, 160, 255)
    if dent:
        img[y + 80:y + 120, x:x + 40] = (0, 0, 0, 0) if alpha else (255, 255, 255, 255)
    if spot:
        img[y + 20:y + 50, x + 30:x + 60] = (0, 0, 255, 255)
    rc.save(path, img)
    return str(path)


def compare(tmp_path, *args):
    code = rc.main(["compare", *args, "--out", str(tmp_path / "out")])
    assert (tmp_path / "out" / "diagnosis.png").is_file()
    return code, json.loads((tmp_path / "out" / "report.json").read_text(encoding="utf-8"))


def test_identical(tmp_path):
    a = draw(tmp_path / "a.png")
    code, r = compare(tmp_path, a, a)
    assert code == 0 and r["current"]["iou"] == 1 and r["regions"] == []
    assert r["current"]["contour_mean_pct"] == 0


def test_dent_is_measured_and_located(tmp_path):
    _, r = compare(tmp_path, draw(tmp_path / "a.png"), draw(tmp_path / "b.png", dent=True))
    assert r["current"]["iou"] == pytest.approx(1 - 1600 / 20000, abs=1e-3)
    x, y, w, h = r["regions"][0]["box"]
    assert abs(x - 100) < 6 and abs(y - 130) < 6 and abs(w - 40) < 10 and abs(h - 40) < 10


def test_plain_background_matches_alpha(tmp_path):
    _, r = compare(tmp_path, draw(tmp_path / "a.png"), draw(tmp_path / "b.png", alpha=False))
    assert r["current"]["iou"] == 1 and r["regions"] == []


def test_framing_error_is_told_apart_from_shape_error(tmp_path):
    _, r = compare(tmp_path, draw(tmp_path / "a.png"), draw(tmp_path / "b.png", x=140, y=80, w=50, h=100))
    assert r["current"]["iou"] < 0.5 and r["current"]["iou_fitted"] > 0.98


def test_inner_color_error_has_no_silhouette_error(tmp_path):
    _, r = compare(tmp_path, draw(tmp_path / "a.png"), draw(tmp_path / "b.png", spot=True))
    assert r["current"]["iou"] == 1 and len(r["regions"]) == 1


def test_gates(tmp_path):
    good, bad = draw(tmp_path / "a.png"), draw(tmp_path / "b.png", dent=True)
    assert compare(tmp_path, good, bad, "--min-iou", "0.95")[0] == 1
    code, r = compare(tmp_path, good, bad, "--before", good)
    assert code == 1 and r["iou_change"] < 0
    assert compare(tmp_path, good, good, "--before", bad)[0] == 0


def test_rejects_other_aspect_and_empty_image(tmp_path):
    a = draw(tmp_path / "a.png")
    rc.save(tmp_path / "wide.png", np.zeros((100, 300, 4), np.uint8))
    rc.save(tmp_path / "empty.png", np.zeros((300, 300, 4), np.uint8))
    for name in ("wide.png", "empty.png"):
        with pytest.raises(SystemExit):
            rc.main(["compare", a, str(tmp_path / name), "--out", str(tmp_path / "out")])


def test_sheet(tmp_path):
    a, b = draw(tmp_path / "ön.png"), draw(tmp_path / "b.png", dent=True)
    out = tmp_path / "sheet.png"
    assert rc.main(["sheet", "--before", a, a, "--after", a, b, "--labels", "front", "side", "--cell", "100", "--out", str(out)]) == 0
    assert rc.load(out).shape[:2] == (2 * (100 + rc.BAR + rc.GAP), 2 * (100 + rc.GAP))
