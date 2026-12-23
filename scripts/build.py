#!/usr/bin/env python3
"""Rebuild or check the files derived from books/.

books/*.json and manifest.json are the source. This script derives:

  chapters/<BOOK>/<chapter>.json   one chapter per file, same records as the book file
  index.json                       book order, names, testament, verses per chapter and titled chapters

    python3 scripts/build.py           rebuild the derived files
    python3 scripts/build.py --check   verify every file against manifest.json and books/

Python 3.8 or later, standard library only.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["book", "chapter", "verse", "text"]
OLD_TESTAMENT_BOOKS = 39


def dump_rows(rows):
    """One record per line, the layout of the book files."""
    lines = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows]
    return "[\n" + ",\n".join(lines) + "\n]\n"


def load():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    books = []
    for position, book in enumerate(manifest["books"], 1):
        raw = (ROOT / book["file"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != book["sha256"]:
            raise SystemExit(f"{book['file']}: SHA-256 does not match manifest.json")
        rows = json.loads(raw)
        if len(rows) != book["references"]:
            raise SystemExit(f"{book['file']}: {len(rows)} records, manifest says {book['references']}")
        chapters = {}
        for row in rows:
            if list(row) != FIELDS or row["book"] != book["id"]:
                raise SystemExit(f"{book['file']}: unexpected record {row}")
            chapters.setdefault(row["chapter"], []).append(row)
        if sorted(chapters) != list(range(1, book["chapters"] + 1)):
            raise SystemExit(f"{book['file']}: chapters are not 1 to {book['chapters']}")
        for number, verses in chapters.items():
            numbers = [v["verse"] for v in verses]
            if numbers != list(range(numbers[0], numbers[0] + len(numbers))) or numbers[0] not in (0, 1):
                raise SystemExit(f"{book['id']} {number}: verses are not numbered from 1 (or a title, 0) without gaps")
        books.append((position, book, chapters))
    return manifest, books


def derived(manifest, books):
    files = {}
    index_books = []
    for position, book, chapters in books:
        for number in sorted(chapters):
            files[f"chapters/{book['id']}/{number}.json"] = dump_rows(chapters[number])
        index_books.append({
            "id": book["id"],
            "name": book["name"],
            "position": position,
            "testament": "OT" if position <= OLD_TESTAMENT_BOOKS else "NT",
            "chapters": book["chapters"],
            "verses": [chapters[n][-1]["verse"] for n in sorted(chapters)],
        })
        titles = [n for n in sorted(chapters) if chapters[n][0]["verse"] == 0]
        if titles:
            index_books[-1]["titles"] = titles
    index = {
        "title": manifest["title"],
        "language": manifest["language"],
        "edition": manifest["edition"],
        "license": manifest["license"],
        "numbering": manifest["numbering"],
        "bookFile": "books/{id}.json",
        "chapterFile": "chapters/{id}/{chapter}.json",
        "emptyReferences": manifest["emptyReferences"],
        "books": index_books,
    }
    lines = ",\n".join("    " + json.dumps(b, ensure_ascii=False, separators=(",", ":")) for b in index_books)
    head = json.dumps({k: v for k, v in index.items() if k != "books"}, ensure_ascii=False, indent=2)
    files["index.json"] = head[:-2] + ',\n  "books": [\n' + lines + "\n  ]\n}\n"
    assert json.loads(files["index.json"]) == index
    return files


def main():
    manifest, books = load()
    files = derived(manifest, books)
    total = sum(len(chapters) for _, _, chapters in books)
    if "--check" in sys.argv:
        on_disk = {p.relative_to(ROOT).as_posix() for p in (ROOT / "chapters").rglob("*.json")} | {"index.json"}
        if on_disk != set(files):
            raise SystemExit(f"derived file list differs: {sorted(on_disk ^ set(files))[:5]}")
        for name, text in files.items():
            if (ROOT / name).read_text(encoding="utf-8") != text:
                raise SystemExit(f"{name}: does not match books/")
        print(f"ok: {len(books)} books, {total} chapters, {manifest['references']} references match manifest.json")
        return
    shutil.rmtree(ROOT / "chapters", ignore_errors=True)
    for name, text in files.items():
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"wrote {total} chapter files and index.json")


if __name__ == "__main__":
    main()
