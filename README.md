# Roots Bible · English translation

Use Roots Bible in free or paid apps, websites and offline readers. Share the wording unchanged, credit Roots and keep the [licence and credits](LICENSE.md). No API key, royalties or mandatory updates.

**[Download all 66 books](https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.1/roots-bible-2026.12.1.zip)** · [Browse the books](books/) · [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/)

Edition **2026.12.1** is an AI-drafted translation awaiting qualified language and editorial review.

## For your AI coding assistant

Paste this instruction alongside the repository link.

> Use https://github.com/MisterKaden/roots-bible-text to add Roots Bible as a separate offline English translation. Read README.md, LICENSE.md and manifest.json first. Import the listed JSON files from one edition after checking their SHA-256 hashes. Use (book, chapter, verse) as the key. Keep text, punctuation, numbering and empty references exactly as supplied. Never generate or complete a verse. Keep study notes and AI responses separate. Add the credit, licence and edition in About. Test the four references below. Only upgrade when I choose a newer release.

## Use the text

[manifest.json](manifest.json) lists the books in reading order. Each book is a UTF-8 JSON array. The developer ZIP also contains SQLite, JSON Lines and plain text. No web service or automatic update is needed.

| File | Use |
| --- | --- |
| [books/GEN.json](books/GEN.json) | One book per file |
| [books/JHN.json](books/JHN.json) | Try a lookup in John |
| `roots.sqlite` in the ZIP | Query the indexed `verses` table. Use `books.position` for reading order |
| `roots.jsonl` in the ZIP | Stream one verse record per line |
| `roots.txt` in the ZIP | Read the English text alone, one nonempty verse per line |
| `SHA256SUMS` in the ZIP | Verify the downloaded files |

Each row has four fields.

```json
{"book":"GEN","chapter":1,"verse":1,"text":"In the beginning God created the heavens and the earth."}
```

### Look up John 3:16

Run from the downloaded folder with Python 3.

```python
import json
from pathlib import Path

john = json.loads(Path("books/JHN.json").read_text(encoding="utf-8"))
print(next(v["text"] for v in john if (v["chapter"], v["verse"]) == (3, 16)))
```

Or in SQLite

```sql
SELECT text FROM verses WHERE book = 'JHN' AND chapter = 3 AND verse = 16;
```

### Check your import

Roots uses Hebrew Old Testament and Greek New Testament numbering. Check the mapping before aligning passages with another edition.

| Reference | Expected result |
| --- | --- |
| GEN 1:1 | Matches the JSON example |
| PSA 3:1 | The psalm heading has its own verse number |
| MAT 17:21 | The text is empty. Verse 22 keeps its number |
| JHN 3:16 | The JSON and SQLite lookups return identical text |

There are 1,189 chapters and 31,170 references. The 15 entries in `emptyReferences` are intentionally blank. Skip them in reading view without renumbering.

### Credit

[Roots Bible](https://www.rootsbible.com/) · [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/) · 2026.12.1

Keep the [licence and source credits](LICENSE.md) with your copy. Only Roots publishes official revisions. To report a wording issue, use the correction form below.

[Explore Roots](https://www.rootsbible.com/) · [Report a correction](https://www.rootsbible.com/contribute#suggest)
