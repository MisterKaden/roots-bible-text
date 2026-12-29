#!/usr/bin/env python3
"""Build data-only npm and Python distributions of the published English text.

Requires local npm, setuptools and wheel; does not publish anything. The
published Bible files are copied byte-for-byte after repository validation.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "roots-bible-text"
PACKAGE = "roots_bible_text"
FILES = ("index.json", "manifest.json", "numbering.json", "translation.json", "LICENSE.md")
DIRS = ("books", "chapters", "usfm")
DESCRIPTION = "Roots Bible, a modern English translation from Hebrew, Aramaic and Greek. A Bible that shows its work."
WEBSITE = "https://www.rootsbible.com/developers"
REPOSITORY = "https://github.com/MisterKaden/roots-bible-text"


def run(*args, cwd=ROOT):
    subprocess.run(args, cwd=cwd, check=True)


def stage_data(target):
    target.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copy2(ROOT / name, target / name)
    for name in DIRS:
        shutil.copytree(ROOT / name, target / name)


def verify_archive(entries, prefix):
    # Every published data file and licence notice must be byte-identical.
    paths = [ROOT / name for name in FILES]
    for name in DIRS:
        paths.extend(p for p in (ROOT / name).rglob("*") if p.is_file())
    for path in paths:
        key = prefix + path.relative_to(ROOT).as_posix()
        if entries(key) != path.read_bytes():
            raise RuntimeError(f"archive data mismatch: {key}")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 scripts/package_data.py OUT_DIR")
    output = Path(sys.argv[1]).resolve()
    output.mkdir(parents=True, exist_ok=True)
    run(sys.executable, "scripts/build.py", "--check")
    run(sys.executable, "scripts/usfm.py", "--check")
    edition = json.loads((ROOT / "manifest.json").read_text())["edition"]
    meta = json.loads((ROOT / "translation.json").read_text())
    if meta["edition"] != edition:
        raise RuntimeError("translation.json edition must match manifest.json")
    readme = f"""# Roots Bible
{DESCRIPTION}

66 books. Edition {edition}. English text only; study notes are not included.
Free for commercial redistribution of the unchanged translation with credit and the licence notices.
See LICENSE.md (Python wheel: roots_bible_text/data/LICENSE.md).

Developer documentation: {WEBSITE}
Source repository: {REPOSITORY}
"""
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        npm = base / "npm"
        stage_data(npm)
        (npm / "README.md").write_text(readme)
        (npm / "package.json").write_text(json.dumps({
            "name": NAME, "version": edition, "description": DESCRIPTION,
            "license": "CC-BY-ND-4.0", "homepage": WEBSITE,
            "repository": {"type": "git", "url": REPOSITORY + ".git"},
            "keywords": ["bible", "scripture", "bible-json", "english-bible", "usfm", "offline"],
            "files": [*FILES, *DIRS, "README.md"],
        }, indent=2) + "\n")
        run("npm", "pack", "--offline", "--ignore-scripts", "--pack-destination", str(output), cwd=npm)
        npm_archive = output / f"{NAME}-{edition}.tgz"
        with tarfile.open(npm_archive, "r:gz") as tar:
            verify_archive(lambda name: tar.extractfile(name).read(), "package/")

        py = base / "python"
        module = py / PACKAGE
        stage_data(module / "data")
        (module / "__init__.py").write_text('"""Published Roots Bible data, available through importlib.resources."""\n')
        (py / "README.md").write_text(readme)
        shutil.copy2(ROOT / "LICENSE.md", py / "LICENSE.md")
        # package_data enumerates every file so setuptools cannot silently omit
        # chapter JSON files or USFM.
        package_files = sorted(p.relative_to(module).as_posix()
                               for p in (module / "data").rglob("*") if p.is_file())
        setup = (
            "from setuptools import setup\n"
            f"setup(name={NAME!r}, version={edition!r}, description={DESCRIPTION!r}, "
            f"url={WEBSITE!r}, long_description=open('README.md').read(), "
            "long_description_content_type='text/markdown', "
            "license='CC BY-ND 4.0 (English Scripture text only)', "
            f"packages={[PACKAGE]!r}, package_data={{{PACKAGE!r}: {package_files!r}}}, "
            "license_files=['LICENSE.md'], python_requires='>=3.8')\n"
        )
        (py / "setup.py").write_text(setup)
        run(sys.executable, "setup.py", "--quiet", "bdist_wheel", "--dist-dir", str(output), cwd=py)
        wheel = output / f"{PACKAGE}-{edition}-py3-none-any.whl"
        with zipfile.ZipFile(wheel) as archive:
            verify_archive(archive.read, f"{PACKAGE}/data/")
        print(f"Verified byte-identical Scripture files and licence in {npm_archive.name} and {wheel.name}.")


if __name__ == "__main__":
    main()
