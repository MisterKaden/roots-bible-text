"""Turn Roots Bible into passages ready for search, embeddings or retrieval.

Each chunk is a run of whole verses from one chapter, with the reference and the verse
range kept as metadata, so an assistant can quote Scripture word for word and cite it.

    python3 rag_chunks.py path/to/repository > chunks.jsonl

Standard library only, Python 3.8 or later.

Roots Bible · CC BY-ND 4.0 · https://www.rootsbible.com/
"""
import json
import sys
from pathlib import Path


def chunks(root, max_chars=1200):
    root = Path(root)
    index = json.loads((root / "index.json").read_text(encoding="utf-8"))
    for book in index["books"]:
        for chapter in range(1, book["chapters"] + 1):
            path = root / "chapters" / book["id"] / f"{chapter}.json"
            verses = [v for v in json.loads(path.read_text(encoding="utf-8")) if v["text"]]
            group, size = [], 0
            for verse in verses + [None]:
                if group and (verse is None or size + len(verse["text"]) > max_chars):
                    # Verse 0 is a psalm's title: it travels with verse 1 and is labelled as the title.
                    first, last = max(group[0]["verse"], 1), max(group[-1]["verse"], 1)
                    span = str(first) if first == last else f"{first}-{last}"
                    yield {
                        "id": f"{book['id']}.{chapter}.{first}-{last}",
                        "reference": f"{book['name']} {chapter}:{span}",
                        "book": book["id"],
                        "chapter": chapter,
                        "firstVerse": first,
                        "lastVerse": last,
                        "translation": "Roots Bible",
                        "edition": index["edition"],
                        "license": index["license"],
                        # Verse numbers stay in the text so a quotation can be cited exactly.
                        "text": " ".join(f"[{v['verse'] or 'title'}] {v['text']}" for v in group),
                    }
                    group, size = [], 0
                if verse is not None:
                    group.append(verse)
                    size += len(verse["text"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    for chunk in chunks(sys.argv[1]):
        print(json.dumps(chunk, ensure_ascii=False))
