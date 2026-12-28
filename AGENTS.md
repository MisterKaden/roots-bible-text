# For coding agents

You are adding Roots Bible to an app, a website or another project. This file is the short path. [llms.txt](llms.txt) has every address and book code.

## What you have

- `chapters/{BOOK}/{chapter}.json` and `books/{BOOK}.json`: JSON arrays of `{"book","chapter","verse","text"}` in reading order.
- `index.json`: the 66 books in order with `id`, `name`, `testament`, `chapters` and `verses` (verses per chapter). Build navigation from this without opening a book.
- `manifest.json`: the edition and the SHA-256 hash of every book file.
- `roots.sqlite`, `roots.jsonl` and `roots.txt` in the [release](https://github.com/MisterKaden/roots-bible-text/releases/tag/v2026.12.2-3).
- `usfm/{NN}-{BOOK}.usfm`: the same text as USFM 3.0, one file per book, for Bible software that imports USFM.
- `schema/` for validation and `examples/` for working code in Python, JavaScript, TypeScript, Swift and SQL.

## Choose a format

| Project | Use |
| --- | --- |
| Website or web app | Fetch `chapters/{BOOK}/{chapter}.json` on demand, or copy `chapters/` into your static files |
| iOS, Android or desktop app | Bundle `roots.sqlite`, or the `books/` folder |
| Server or script | `roots.sqlite`, or `roots.jsonl` loaded into your own store |
| Search, embeddings or retrieval | `examples/python/rag_chunks.py` writes citable passages |
| Bible software that imports USFM | The `usfm/` folder, or `roots-bible-2026.12.2-usfm.zip` from the release |
| An assistant with a fetch tool | Read one chapter file per passage. It is a few kilobytes |

## Steps

1. Pin one tag, such as `v2026.12.2-3`. Do not read from `main` in production.
2. Copy the files into the project, or fetch them from the pinned address. Check the book hashes against `manifest.json`. `python3 scripts/build.py --check` does this for a full copy.
3. Key every record by `(book, chapter, verse)`. Keep the order of the files.
4. Store and show `text` exactly as supplied, including punctuation and capitals such as `LORD`.
5. Keep the empty references (15 in edition 2026.12.1, 16 from 2026.12.2). Show nothing for them and do not renumber.
6. Add the credit and the edition where the project lists its sources: `Roots Bible · CC BY-ND 4.0 · 2026.12.2`, linked to https://www.rootsbible.com/ and https://creativecommons.org/licenses/by-nd/4.0/. Keep `LICENSE.md` with the copy.
7. Test these four: GEN 1:1 reads `In the beginning God created the heavens and the earth.` From edition 2026.12.2, PSA 3:0 is the psalm's title and PSA 3:1 begins `O LORD, how many my foes have become!` (in 2026.12.1 the title is PSA 3:1). MAT 17:21 is empty and verse 22 keeps its number. JHN 3:16 is the same in every format.

## Never

- Never generate, complete, correct or reword a verse. If the text looks wrong, report it at https://www.rootsbible.com/contribute#suggest.
- Never mix generated text or study notes into the Scripture text. Keep them visibly apart.
- Never align verse numbers with another translation without checking the edition. From 2026.12.2 Roots uses English numbering with psalm titles as verse 0; 2026.12.1 uses Hebrew Old Testament and Greek New Testament numbering. `numbering.json` maps one to the other.
- Never upgrade the edition on your own. The person you work for chooses when.

## Changing this repository

`books/` and `manifest.json` are the published edition and are not edited by hand. `chapters/` and `index.json` are derived from them by `python3 scripts/build.py`. Run `python3 scripts/build.py --check` before any commit. `python3 scripts/release.py OUT_DIR` builds the release files of the edition (`roots.jsonl`, `roots.sqlite`, `roots.txt`, the ZIP and their checksums).
