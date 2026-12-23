#!/usr/bin/env python3
"""Build the release files of the edition in manifest.json.

    python3 scripts/release.py OUT_DIR

Writes, from books/ alone:

  roots.jsonl                 one verse record per line, in reading order
  roots.sqlite                tables verses(book, chapter, verse, text) and books(position, id, name)
  roots.txt                   the English text, one nonempty record per line
  SHA256SUMS                  hashes of the three files above
  roots-bible-<edition>.zip   the three files with books/, manifest.json, numbering.json, README.md,
                              CHANGELOG.md, LICENSE.md and their own SHA256SUMS
  roots-bible-<edition>.zip.sha256

The same input gives the same bytes, except roots.sqlite across SQLite versions.
Python 3.8 or later, standard library only. Run scripts/build.py --check first.
"""
import hashlib
import json
import sqlite3
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTRA = ["LICENSE.md", "README.md", "CHANGELOG.md", "manifest.json", "numbering.json"]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    edition = manifest["edition"]
    rows = []
    for book in manifest["books"]:
        raw = (ROOT / book["file"]).read_bytes()
        if sha(raw) != book["sha256"]:
            raise SystemExit(f"{book['file']}: SHA-256 does not match manifest.json")
        rows.extend(json.loads(raw))
    if len(rows) != manifest["references"]:
        raise SystemExit(f"{len(rows)} records, manifest says {manifest['references']}")

    jsonl = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)
    (out / "roots.jsonl").write_text(jsonl, encoding="utf-8")
    (out / "roots.txt").write_text("".join(r["text"] + "\n" for r in rows if r["text"]), encoding="utf-8")

    db_path = out / "roots.sqlite"
    db_path.unlink(missing_ok=True)
    db = sqlite3.connect(db_path)
    db.execute("CREATE TABLE books (position INTEGER PRIMARY KEY, id TEXT UNIQUE NOT NULL, name TEXT NOT NULL)")
    db.execute("CREATE TABLE verses (book TEXT NOT NULL REFERENCES books(id), chapter INTEGER NOT NULL, "
               "verse INTEGER NOT NULL, text TEXT NOT NULL, PRIMARY KEY(book, chapter, verse)) WITHOUT ROWID")
    db.executemany("INSERT INTO books VALUES (?, ?, ?)",
                   [(i, b["id"], b["name"]) for i, b in enumerate(manifest["books"], 1)])
    db.executemany("INSERT INTO verses VALUES (?, ?, ?, ?)",
                   [(r["book"], r["chapter"], r["verse"], r["text"]) for r in rows])
    db.commit()
    db.execute("VACUUM")
    db.close()

    singles = ["roots.jsonl", "roots.sqlite", "roots.txt"]
    (out / "SHA256SUMS").write_text(
        "".join(f"{sha((out / n).read_bytes())}  {n}\n" for n in singles), encoding="utf-8")

    members = {n: (ROOT / n).read_bytes() for n in EXTRA}
    members.update({b["file"]: (ROOT / b["file"]).read_bytes() for b in manifest["books"]})
    members.update({n: (out / n).read_bytes() for n in singles})
    members["SHA256SUMS"] = "".join(f"{sha(members[n])}  {n}\n" for n in sorted(members)).encode("utf-8")
    year, month = (int(x) for x in edition.split(".")[:2])
    zip_name = f"roots-bible-{edition}.zip"
    with zipfile.ZipFile(out / zip_name, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, date_time=(year, month, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, members[name])
    (out / f"{zip_name}.sha256").write_text(f"{sha((out / zip_name).read_bytes())}  {zip_name}\n", encoding="utf-8")
    print(f"edition {edition}: {len(rows)} records, {sum(1 for r in rows if r['text'])} with text")
    for path in sorted(out.iterdir()):
        print(f"  {path.name}  {path.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
