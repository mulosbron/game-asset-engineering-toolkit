#!/usr/bin/env python3
"""
Offline tests for the toolkit layout, the script entry points and the module test files.
Scripts that need Blender, basicsr or a GPU stack are only checked for presence.

  python scripts/test_toolkit.py
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS, TOOLS = ROOT / "scripts", ROOT / "tools"
sys.path.insert(0, str(SCRIPTS))
sys.dont_write_bytecode = True

import validate_toolkit  # noqa: E402

# Run inside Blender, need basicsr, or read a file path instead of flags.
NO_HELP = {
    "harmonizer_inventory_blender.py", "harmonizer_normalize_blender.py", "harmonizer_texel_blender.py",
    "harmonizer_fix_basicsr.py", "pixel_size.py", "test_toolkit.py",
}
DOCS = [ROOT / "SKILL.md", ROOT / "README.md", *sorted((ROOT / "agents").glob("*.md")), *sorted((ROOT / "references").glob("*.md"))]
TEXT_SUFFIXES = {".md", ".json", ".py", ".gd", ".gdshader", ".cs", ".shader", ".hlsl", ".glsl", ".mjs", ".js", ".ts", ".txt", ".csv"}


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-B", "-X", "utf8", str(SCRIPTS / args[0]), *args[1:]], cwd=ROOT,
                          capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)


class Layout(unittest.TestCase):
    def test_validator(self):
        self.assertEqual(validate_toolkit.check(ROOT, allow_temp=True), [])

    def test_agent_front_matter_paths_exist(self):
        for p in (ROOT / "agents").glob("*.md"):
            front = p.read_text(encoding="utf-8").split("---")[1]
            for path in re.findall(r"^  - ((?:references|scripts|tools)/\S+)$", front, flags=re.M):
                self.assertTrue((ROOT / path).is_file(), f"{p.name}: {path}")

    def test_every_file_is_reachable(self):
        docs = re.sub(r"```text.*?```", "", "\n".join(p.read_text(encoding="utf-8") for p in DOCS), flags=re.S)
        docs += "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in SCRIPTS.glob("*.py"))
        for folder in ("references", "scripts", "tools"):
            for p in (ROOT / folder).iterdir():
                if p.is_file():
                    with self.subTest(p.name):
                        self.assertTrue(p.name in docs or p.stem in docs, f"{folder}/{p.name} is not named anywhere")

    def test_documented_paths_exist(self):
        for md in DOCS:
            text = md.read_text(encoding="utf-8")
            for path in re.findall(r"(?<![\w/.-])(?:scripts|tools)/[\w-]+(?:\.[\w-]+)*\.(?:py|json|md|mjs)\b", text):
                with self.subTest(f"{md.name}: {path}"):
                    self.assertTrue((ROOT / path).is_file(), f"{md.name}: {path}")

    def test_command_paths_exist(self):
        for md in DOCS:
            text = md.read_text(encoding="utf-8")
            with self.subTest(md.name):
                self.assertIsNone(re.search(r"\.\./[a-z0-9]+/scripts/", text), f"{md.name} names an old skill folder")
                for path in re.findall(r"<skill-dir>/([\w./-]*\w)", text):
                    if "<" not in path and "/" in path:
                        self.assertTrue((ROOT / path).exists(), f"{md.name}: {path}")

    def test_no_em_dash(self):
        for p in [*DOCS, *TOOLS.iterdir(), *SCRIPTS.glob("*.py")]:
            if p.suffix in TEXT_SUFFIXES:
                with self.subTest(p.name):
                    self.assertNotIn("\u2014", p.read_text(encoding="utf-8", errors="replace"), p.name)

    def test_no_old_layout_paths(self):
        for md in DOCS:
            text = md.read_text(encoding="utf-8")
            for old in ("skills/", "catalogs/", "exports/"):
                hits = re.findall(r"(?<![\w/.:-])" + re.escape(old) + r"[\w.-]+", text)
                with self.subTest(f"{md.name}: {old}"):
                    self.assertEqual(hits, [], f"{md.name} still names {hits[:3]}")


class Commands(unittest.TestCase):
    def test_help(self):
        for p in sorted(SCRIPTS.glob("*.py")):
            if p.name in NO_HELP or p.name.startswith("test_") or p.name.startswith("forge_"):
                continue
            with self.subTest(p.name):
                r = run(p.name, "--help")
                self.assertEqual(r.returncode, 0, r.stderr[-600:])


@unittest.skipUnless(importlib.util.find_spec("pytest"), "pytest is not installed")
class ModuleTests(unittest.TestCase):
    def test_module_test_files(self):
        for p in sorted(SCRIPTS.glob("test_*.py")):
            if p.name == "test_toolkit.py":
                continue
            with self.subTest(p.name):
                r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", str(p)],
                                   cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
                self.assertEqual(r.returncode, 0, r.stdout[-800:])


if __name__ == "__main__":
    unittest.main(verbosity=1)
