#!/usr/bin/env python3
"""Build or check the USFM files of the edition in manifest.json.

    python3 scripts/usfm.py            rebuild usfm/ from books/
    python3 scripts/usfm.py --check    verify usfm/ against books/
    python3 scripts/usfm.py OUT_DIR    write the USFM download to OUT_DIR

books/*.json and manifest.json are the source. This script derives:

  usfm/<NN>-<BOOK>.usfm            one USFM 3.0 file per book, numbered as Paratext numbers them
                                   (01-GEN to 39-MAL, 41-MAT to 67-REV)
  roots-bible-<edition>-usfm.zip   the 66 files with LICENSE.md and their SHA256SUMS (OUT_DIR only)
  roots-bible-<edition>-usfm.zip.sha256

The wording is the wording of books/, unchanged. What the USFM adds is layout only:

  - Each chapter is one paragraph (\\p). The edition records no paragraph or poetry breaks.
  - A psalm's title (verse 0) is the \\d line of its psalm.
  - A reference with no text (see emptyReferences in manifest.json) is a \\v marker with nothing after it,
    so every verse keeps its number.

Every file is read back and compared with books/ before anything is kept. The same input gives the same
bytes. Python 3.8 or later, standard library only. Run scripts/build.py --check first.
"""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHORT = ("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song "
         "Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom "
         "1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude "
         "Rev").split()
OLD_TESTAMENT_BOOKS = 39


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_name(position, book_id):
    """Paratext leaves 40 unused between Malachi and Matthew."""
    number = position if position <= OLD_TESTAMENT_BOOKS else position + 1
    return f"{number:02d}-{book_id}.usfm"


def book_usfm(manifest, position, book, rows):
    name = book["name"]
    lines = [
        f"\\id {book['id']} {manifest['title']}, edition {manifest['edition']}, English",
        "\\usfm 3.0",
        "\\ide UTF-8",
        f"\\rem {manifest['title']}, edition {manifest['edition']}. {manifest['source']}",
        f"\\rem Licence: CC BY-ND 4.0, {manifest['licenseUrl']}. The wording must stay as published.",
        f"\\h {name}",
        f"\\toc1 {name}",
        f"\\toc2 {name}",
        f"\\toc3 {SHORT[position - 1]}",
        f"\\mt1 {name}",
    ]
    if book["id"] == "PSA":
        lines.append("\\cl Psalm")
    chapter = None
    for row in rows:
        text = row["text"]
        if "\\" in text or "\n" in text or text != text.strip():
            raise SystemExit(f"{row['book']} {row['chapter']}:{row['verse']}: text cannot be written as USFM")
        if row["chapter"] != chapter:
            chapter = row["chapter"]
            lines.append(f"\\c {chapter}")
            if row["verse"] == 0:
                lines.append(f"\\d {text}")
                lines.append("\\p")
                continue
            lines.append("\\p")
        lines.append(f"\\v {row['verse']} {text}".rstrip())
    return "\n".join(lines) + "\n"


def read_back(book_id, usfm):
    """The verse records a USFM file of this script holds, for the comparison with books/."""
    rows, chapter = [], None
    for line in usfm.splitlines():
        marker, _, rest = line.partition(" ")
        if marker == "\\c":
            chapter = int(rest)
        elif marker == "\\d":
            rows.append({"book": book_id, "chapter": chapter, "verse": 0, "text": rest})
        elif marker == "\\v":
            match = re.fullmatch(r"(\d+)(?: (.*))?", rest)
            rows.append({"book": book_id, "chapter": chapter, "verse": int(match.group(1)),
                         "text": match.group(2) or ""})
    return rows


def main():
    if len(sys.argv) > 2:
        raise SystemExit(__doc__)
    target = sys.argv[1] if len(sys.argv) == 2 else None
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    edition = manifest["edition"]
    if len(manifest["books"]) != len(SHORT):
        raise SystemExit(f"{len(manifest['books'])} books in manifest.json, {len(SHORT)} short names here")
    files, total, empty = {}, 0, []
    for position, book in enumerate(manifest["books"], 1):
        raw = (ROOT / book["file"]).read_bytes()
        if sha(raw) != book["sha256"]:
            raise SystemExit(f"{book['file']}: SHA-256 does not match manifest.json")
        rows = json.loads(raw)
        usfm = book_usfm(manifest, position, book, rows)
        if read_back(book["id"], usfm) != rows:
            raise SystemExit(f"{book['id']}: the USFM does not read back as books/{book['id']}.json")
        files[file_name(position, book["id"])] = usfm.encode("utf-8")
        total += len(rows)
        empty += [f"{r['book']}.{r['chapter']}.{r['verse']}" for r in rows if not r["text"]]
    if total != manifest["references"] or empty != manifest["emptyReferences"]:
        raise SystemExit(f"{total} records and {len(empty)} empty; manifest.json says otherwise")

    folder = ROOT / "usfm"
    if target == "--check":
        on_disk = {p.name for p in folder.glob("*")}
        if on_disk != set(files):
            raise SystemExit(f"usfm/ file list differs: {sorted(on_disk ^ set(files))[:5]}")
        for name, data in files.items():
            if (folder / name).read_bytes() != data:
                raise SystemExit(f"usfm/{name}: does not match books/")
        print(f"ok: {len(files)} USFM files, {total} records match books/")
        return
    if target is None:
        folder.mkdir(exist_ok=True)
        for old in folder.glob("*.usfm"):
            old.unlink()
        for name, data in files.items():
            (folder / name).write_bytes(data)
        print(f"wrote {len(files)} USFM files, {total} records read back the same as books/")
        return

    out = Path(target)
    out.mkdir(parents=True, exist_ok=True)
    members = {f"usfm/{name}": data for name, data in files.items()}
    members["LICENSE.md"] = (ROOT / "LICENSE.md").read_bytes()
    members["SHA256SUMS"] = "".join(f"{sha(members[n])}  {n}\n" for n in sorted(members)).encode("utf-8")
    year, month = (int(x) for x in edition.split(".")[:2])
    zip_name = f"roots-bible-{edition}-usfm.zip"
    with zipfile.ZipFile(out / zip_name, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, date_time=(year, month, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, members[name])
    (out / f"{zip_name}.sha256").write_text(f"{sha((out / zip_name).read_bytes())}  {zip_name}\n", encoding="utf-8")
    print(f"edition {edition}: {len(files)} USFM files, {total} records read back the same as books/")
    print(f"  {zip_name}  {(out / zip_name).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
