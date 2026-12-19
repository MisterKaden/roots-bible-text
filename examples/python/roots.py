"""Read Roots Bible from a local copy of the repository or straight from the CDN.

Standard library only, Python 3.8 or later.

    from roots import Roots

    bible = Roots()                       # reads from the CDN
    bible = Roots("path/to/repository")   # or from a local copy

    bible.verse("JHN", 3, 16)             # the text of one verse
    bible.chapter("PSA", 23)              # a list of verse records
    bible.passage("John 3:16-18")         # records for a written reference
    bible.reference("JHN", 3, 16)         # "John 3:16"

Roots Bible · CC BY-ND 4.0 · https://www.rootsbible.com/
"""
import json
import re
import urllib.request
from pathlib import Path

# Pinned to one edition, so the text never changes under you.
CDN = "https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.1-3"

# Names people write that differ from the name in index.json.
ALIASES = {"psalm": "PSA", "song of solomon": "SNG", "revelations": "REV"}


class Roots:
    def __init__(self, source=CDN):
        self.source = str(source).rstrip("/")
        self.index = self._read("index.json")
        self.books = {book["id"]: book for book in self.index["books"]}
        self._names = {book["name"].lower(): book["id"] for book in self.index["books"]}
        self._names.update(ALIASES)

    def _read(self, name):
        if self.source.startswith(("http://", "https://")):
            with urllib.request.urlopen(f"{self.source}/{name}") as response:
                return json.load(response)
        return json.loads(Path(self.source, name).read_text(encoding="utf-8"))

    def chapter(self, book, chapter):
        """Every verse record of one chapter, in order."""
        if book not in self.books or not 1 <= chapter <= self.books[book]["chapters"]:
            raise KeyError(f"no such chapter: {book} {chapter}")
        return self._read(f"chapters/{book}/{chapter}.json")

    def verse(self, book, chapter, verse):
        """The text of one verse. Empty for the references in index['emptyReferences']."""
        for record in self.chapter(book, chapter):
            if record["verse"] == verse:
                return record["text"]
        raise KeyError(f"no such verse: {book} {chapter}:{verse}")

    def reference(self, book, chapter, verse=None):
        """A readable reference, such as 'John 3:16'."""
        name = self.books[book]["name"]
        return f"{name} {chapter}" if verse is None else f"{name} {chapter}:{verse}"

    def parse(self, reference):
        """'John 3:16', 'JHN 3:16-18', '1 John 4:8' or 'Psalm 23' to (book, chapter, first, last)."""
        match = re.fullmatch(r"\s*(.+?)\s+(\d+)(?::(\d+)(?:\s*-\s*(\d+))?)?\s*", reference)
        if not match:
            raise ValueError(f"cannot read reference: {reference!r}")
        name, chapter, first, last = match.groups()
        book = name.upper() if name.upper() in self.books else self._names.get(name.lower())
        if book is None:
            raise ValueError(f"unknown book: {name!r}")
        chapter = int(chapter)
        if not 1 <= chapter <= self.books[book]["chapters"]:
            raise ValueError(f"{self.books[book]['name']} has no chapter {chapter}")
        count = self.books[book]["verses"][chapter - 1]
        first = int(first) if first else 1
        last = int(last) if last else (first if match.group(3) else count)
        if not 1 <= first <= last <= count:
            raise ValueError(f"{self.reference(book, chapter)} has verses 1 to {count}")
        return book, chapter, first, last

    def passage(self, reference):
        """The verse records for a written reference within one chapter."""
        book, chapter, first, last = self.parse(reference)
        return [r for r in self.chapter(book, chapter) if first <= r["verse"] <= last]


if __name__ == "__main__":
    import sys

    bible = Roots(sys.argv[1]) if len(sys.argv) > 1 else Roots()
    for record in bible.passage("John 3:16-17"):
        print(bible.reference(record["book"], record["chapter"], record["verse"]), record["text"])
    print(f"Roots Bible · CC BY-ND 4.0 · {bible.index['edition']}")
