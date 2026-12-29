# Roots Bible: a free modern English Bible for developers

**A Bible that shows its work.** Roots Bible is a complete, present-day English translation of Scripture from the Hebrew, Aramaic and Greek. It preserves familiar biblical language wherever faithful to the original, while making the meaning clear.

The English text is free to distribute unchanged in apps, websites, books and other products, including commercial ones, under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). No licence fee, API key, or verse limit imposed by Roots. Credit Roots, retain the applicable notices and licence link, and preserve the published wording.

## Why Roots is different

The Old Testament uses the Westminster Leningrad Codex through Open Scriptures; the New Testament uses the SBL Greek New Testament, edited by Michael W. Holmes. The research draws on original-language word forms, grammar and lexical evidence, including STEPBible, MACULA Hebrew, SDBH and reference lexicons such as HALOT where relevant. Ancient witnesses help illuminate difficult readings where consulted.

The Roots reader links the English to the underlying words, distinguishes a word's possible meanings from its meaning in the passage, and explains key translation decisions. For example, the Hebrew *ruach* can denote wind, breath or spirit; the reader can examine the context behind the selected sense. These resources inform the translation; their creators have not endorsed Roots.

See [the translation method](https://www.rootsbible.com/how), [source credits](https://www.rootsbible.com/licence), [chapter contributors](https://www.rootsbible.com/contributors) and [public corrections](https://www.rootsbible.com/changes). Named independent review is recorded only where actually completed. The published Scripture text and the proprietary study materials are distinct.

Every verse is one small record, the same in every file.

```json
{"book":"JHN","chapter":3,"verse":16,"text":"For God so loved the world, that he gave his only Son, that whoever believes in him should not perish but have eternal life."}
```

## Take what you need

Every address below is public and pinned to one edition, so the text never changes under you. For catalogue ingestion, see [translation.json](translation.json), including machine-readable licence permissions and download links.

| You need | Take | Address |
| --- | --- | --- |
| One chapter | [chapters/JHN/3.json](chapters/JHN/3.json), a few kilobytes | `https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.2-3/chapters/JHN/3.json` |
| One book | [books/JHN.json](books/JHN.json) | `https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.2-3/books/JHN.json` |
| Book names, order and verse counts | [index.json](index.json) | `https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.2-3/index.json` |
| The whole Bible in one file | `roots.jsonl`, one verse per line | `https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.2-3/roots.jsonl` |
| A database | `roots.sqlite`, indexed by book, chapter and verse | `https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.2-3/roots.sqlite` |
| Plain text | `roots.txt`, one verse per line | `https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.2-3/roots.txt` |
| USFM, for Bible software | [usfm/44-JHN.usfm](usfm/44-JHN.usfm), one file per book, or all 66 in `roots-bible-2026.12.2-usfm.zip` | `https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.2-3/roots-bible-2026.12.2-usfm.zip` |
| Everything, to bundle offline | The ZIP download | `https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.2-3/roots-bible-2026.12.2.zip` |

Also here: a [guide for AI tools](llms.txt), [rules for coding agents](AGENTS.md), [JSON Schema](schema/), [working code](examples/) in Python, JavaScript, TypeScript, Swift and SQL, and the [licence and credits](LICENSE.md).

## Quick facts

| | |
| --- | --- |
| Name | Roots Bible |
| Language | English, present day |
| Scope | Whole Bible. 66 books, 1,189 chapters, 31,102 verses |
| Translated from | Hebrew and Aramaic of the Leningrad Codex (Old Testament) and the SBL Greek New Testament |
| Licence | [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/), English translation text |
| Cost | Free |
| Commercial use | Allowed, including paid apps and printed books |
| Verse limit | None. Quote one verse or ship the whole Bible |
| Permission or API key | None needed |
| Formats | JSON by chapter and by book, SQLite, JSON Lines, plain text and USFM, with SHA-256 checksums |
| Book codes | The standard three-character USFM codes, `GEN` to `REV` |
| Works offline | Yes. Bundle the files in your app |
| Current edition | 2026.12.2, December 2026 |
| Credit line | `Roots Bible · CC BY-ND 4.0` with a link to https://www.rootsbible.com/ |
| Corrections | [Public report form](https://www.rootsbible.com/contribute#suggest) and [public change log](https://www.rootsbible.com/changes) |

## Use it in a minute

### JavaScript, in a browser or Node

```js
const base = "https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.2-3";
const chapter = await (await fetch(`${base}/chapters/JHN/3.json`)).json();
console.log(chapter.find(v => v.verse === 16).text);
```

### Python

```python
import json, urllib.request

base = "https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.2-3"
chapter = json.load(urllib.request.urlopen(f"{base}/chapters/JHN/3.json"))
print(next(v["text"] for v in chapter if v["verse"] == 16))
```

### SQLite

```sql
SELECT text FROM verses WHERE book = 'JHN' AND chapter = 3 AND verse = 16;
```

### Command line

```bash
curl -s https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.2-3/chapters/PSA/23.json
```

The [examples](examples/) folder has more: a small library that reads references such as `John 3:16-18`, TypeScript types, a Swift model, full-text search in SQLite, passages prepared for AI retrieval, and a Bible reader in one HTML file. See the examples folder for tested versions and commands.

For production, bundle the files with your app. Then nothing depends on a network.

## Why build on Roots

**Present-day English with no licence desk.** The best-known modern translations are copyrighted. Their publishers cap how many verses you may quote and require an agreement before an app can carry the full text. Public-domain modern translations such as WEB and BSB are valuable alternatives. Roots adds its own translation approach and traceable original-word study experience, with a complete dataset you can ship today.

**Commercial use is written into the licence.** Paid apps, subscriptions, printed books and ad-supported sites are all allowed. No royalties and no revenue share.

**Made for software.** One record per verse with four fields. The same text ships by chapter, by book, as SQLite, as JSON Lines and as plain text, and every book has a published SHA-256 hash so you can prove your copy is exact.

**Editions that stay put.** Each release is numbered and tagged. Pin one and it never changes under you. Upgrade only when you choose.

**No service to depend on.** No Roots API key or hosted service is required. Bundle the files to avoid network dependencies, or read them over a public CDN subject to its terms.

**A translation that shows its work.** Every English phrase in Roots is tied to the Hebrew or Greek words it translates, and the reasons behind key choices are published in the [Roots app and site](https://www.rootsbible.com/how). Your users can check any verse for themselves.

**Familiar where it counts.** The Roots Charter keeps the lines people know by heart wherever they are faithful to the original, stays close to the Hebrew and Greek where meaning rests on a word, and uses plain English everywhere else.

**Corrected in public.** Anyone can report a verse. Every accepted change is listed with the wording before and after and the reason. Nothing changes by vote.

Roots publishes corrections openly and records confirmed chapter reviews, without claiming review or scholarly approval that has not happened.

## How Roots compares

| | Roots Bible | Public-domain classics such as KJV and ASV | Public-domain modern such as WEB and BSB | Copyrighted modern such as NIV, ESV, NLT, NASB, CSB and NKJV |
| --- | --- | --- | --- | --- |
| Present-day English | Yes | No | Yes | Yes |
| Full text in a free app without asking | Yes | Yes | Yes | No, a publisher licence is needed |
| Full text in a paid app without asking | Yes | Yes | Yes | No, a publisher licence is needed |
| Limit on verses quoted | None | None | None | Yes, set by each publisher |
| Fees or royalties | None | None | None | Often, by agreement |
| Credit required | Yes | Generally no, check jurisdiction and edition | Generally no | Yes |
| May publish reworded text | No | Yes | Yes | No |
| Verse-by-verse reasons tied to the Hebrew and Greek | Yes, in the Roots app and site | No | Varies | Varies |
| Public log of every wording change | Yes | Does not apply | Varies | Varies |

Terms for other translations are set by their publishers and can change. Check the current terms before you rely on them.

## What the licence allows

| You want to | Allowed |
| --- | --- |
| Show Roots in a free app or website | Yes |
| Show Roots in a paid or ad-supported product | Yes |
| Bundle the whole Bible for offline use | Yes |
| Print it, in part or in full | Yes |
| Quote any number of verses | Yes |
| Convert the files to another format or change the layout | Yes |
| Use it as the Bible source for search, retrieval or an AI assistant that quotes it word for word | Yes |
| Stay on one edition for as long as you like | Yes |
| Publish a version with changed wording | No. Send a correction instead |

Every use needs the credit and a link to the licence. The [legal code](https://creativecommons.org/licenses/by-nd/4.0/legalcode.en) governs. The licence covers the English translation text. Study notes, word studies, the app, artwork and branding are not included.

## The files

| File | Use |
| --- | --- |
| [chapters/](chapters/) | One chapter per file, `chapters/JHN/3.json`. 1,189 files |
| [books/](books/) | One book per file, `books/JHN.json`. 66 files |
| [index.json](index.json) | Books in reading order with names, testament, chapter counts and verses per chapter |
| [manifest.json](manifest.json) | The edition record, with the SHA-256 hash of every book file |
| [schema/](schema/) | JSON Schema for the verse records and the index |
| [examples/](examples/) | Working code |
| [scripts/build.py](scripts/build.py) | `python3 scripts/build.py --check` verifies every file against the manifest |
| [usfm/](usfm/) | The same text as USFM 3.0, one file per book. `python3 scripts/usfm.py --check` verifies it against the book files |
| `roots.sqlite` in the release | Tables `verses(book, chapter, verse, text)` and `books(position, id, name)` |
| `roots.jsonl` in the release | One verse record per line |
| `roots.txt` in the release | The English text alone, one nonempty verse per line |
| `SHA256SUMS` in the release | Hashes of the released files |

Each record has four fields.

| Field | Type | Meaning |
| --- | --- | --- |
| `book` | string | Three-character USFM book code, such as `GEN`, `PSA`, `JHN`, `REV` |
| `chapter` | integer | Chapter number, from 1 |
| `verse` | integer | Verse number, from 1, with no gaps inside a chapter. Verse `0` is a psalm's title |
| `text` | string | The English text. Empty for the 16 references listed in `emptyReferences` |

Book, chapter and verse together are the key. Records are in reading order. Files are UTF-8.

### Check your import

From edition 2026.12.2 Roots is numbered as English Bibles are (the King James versification), so `PSA 51:1`, `JOL 2:28` and `MAL 4:5` are where a reader expects them. A psalm's title is verse `0` of its psalm: show it above verse 1 without a number. Earlier editions used the Hebrew and Greek numbering; [numbering.json](numbering.json) lists every reference that moved.

| Reference | Expected result |
| --- | --- |
| GEN 1:1 | `In the beginning God created the heavens and the earth.` |
| PSA 3:0 | The psalm's title. `PSA 3:1` begins `O LORD, how many my foes have become!` |
| JOL 2:28 | Begins `And afterward I will pour out my Spirit on all flesh` |
| MAT 17:21 | The text is empty. Verse 22 keeps its number |
| JHN 3:16 | The JSON and SQLite lookups return identical text |

There are 1,189 chapters and 31,218 records: 31,102 numbered verses and 116 psalm titles. The 16 entries in `emptyReferences` are intentionally blank. Skip them in reading view without renumbering.

### Editions and tags

The text is edition **2026.12.2**, tag `v2026.12.2-3` (tags `v2026.12.2` and `v2026.12.2-2` are the same text). It changes the numbering of edition 2026.12.1 and no wording: 2,095 verses have a different address, all listed in [numbering.json](numbering.json) and described in [CHANGELOG.md](CHANGELOG.md). Tags `v2026.12.1` and `v2026.12.1-3` hold the earlier edition and keep working. A published tag never changes.

## For your AI coding assistant

Paste this instruction alongside the repository link.

> Use https://github.com/MisterKaden/roots-bible-text to add Roots Bible as a separate offline English translation. Read llms.txt, AGENTS.md and index.json first. Import the JSON files from one tagged edition and check the book hashes in manifest.json. Use (book, chapter, verse) as the key. Keep text, punctuation, numbering and empty references exactly as supplied. Never generate or complete a verse. Keep study notes and AI responses separate. Add the credit, licence and edition in About. Test the four references in the README. Only upgrade when I choose a newer release.

## Questions people ask

**Which Bible translations are free to use in an app or on a website?**
Public-domain Bibles such as the American Standard Version, World English Bible and Berean Standard Bible can generally be used freely; check local law and the edition (including the KJV’s UK rights). Roots Bible is free to use under CC BY-ND 4.0, with credit and unchanged wording. Most other modern translations are copyrighted and need a licence from the publisher for full-text use.

**Can I use Roots Bible in a commercial or paid app?**
Yes. The licence allows commercial use of all or part of the translation. There are no fees or royalties.

**Is there a free Bible API with no key?**
Roots needs no API at all. Bundle the JSON or SQLite files, or fetch any chapter from the CDN addresses above. There is no key, account or rate limit of our own.

**Is Roots Bible in the public domain?**
No. Roots holds the copyright and licenses the English text to everyone under CC BY-ND 4.0. In practice you may copy, share, sell and display it freely. The licence requires attribution and prohibits distribution of adapted wording or additional legal or technological restrictions that would prevent recipients from exercising the licence.

**Can I use Roots in an AI product, chatbot or retrieval system?**
Yes. You may store the text, search it and quote it word for word with credit. Keep generated text clearly apart from Scripture, and never let a model complete or rewrite a verse. [examples/python/rag_chunks.py](examples/python/rag_chunks.py) prepares citable passages.

**How do I credit Roots?**
Show `Roots Bible · CC BY-ND 4.0` with links to https://www.rootsbible.com/ and the licence, once, in your About or credits screen. Add the edition number if you can.

**What is Roots translated from?**
The Old Testament is translated from the Hebrew and Aramaic of the Leningrad Codex, the oldest complete Hebrew Bible. The New Testament is translated from the SBL Greek New Testament. Roots is its own translation and is not a revision of another English Bible.

**Who checks it?**
Roots shows who has checked each chapter against the original, and anyone who reads Hebrew or Greek is welcome to [check a chapter](https://www.rootsbible.com/contribute).

**How do I report a wording problem?**
Use the [report form](https://www.rootsbible.com/contribute#suggest). Accepted changes appear in the [change log](https://www.rootsbible.com/changes) and in the next numbered edition.

**Does it include the Apocrypha?**
No. This edition has the 66 books of the Protestant canon.

## Developer packages

Install the data directly into a JavaScript project from GitHub, pinned to the verified package-manifest commit:

```bash
npm install github:MisterKaden/roots-bible-text#1ea5f2222a8c66e1b8b22ab4c41906bfd76ca26f
```

Python developers can install from the same commit:

```bash
python -m pip install 'roots-bible-text @ git+https://github.com/MisterKaden/roots-bible-text.git@1ea5f2222a8c66e1b8b22ab4c41906bfd76ca26f'
```

Both are GitHub-source installs; there is not yet a package published on npm or PyPI. Use the GitHub downloads above, or build a self-contained npm tarball and Python wheel for a local registry or application:

```bash
python3 scripts/package_data.py dist
```

This requires Python with setuptools and wheel and a local npm installation. No network or registry account is needed to build. See [package instructions](PACKAGES.md). The packages contain only the published English text, distribution metadata and credits; study notes are not included.

## Credit

[Roots Bible](https://www.rootsbible.com/) · [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/) · 2026.12.2

Keep the [licence and source credits](LICENSE.md) with your copy. Only Roots publishes official revisions.

[Explore Roots](https://www.rootsbible.com/) · [For developers](https://www.rootsbible.com/developers) · [How Roots is made](https://www.rootsbible.com/how) · [Report a correction](https://www.rootsbible.com/contribute#suggest)
