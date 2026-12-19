# Roots Bible: a free modern English Bible for apps, websites and AI

Roots Bible is a new English translation of all 66 books, made from the Hebrew, Aramaic and Greek. The full text is free to use in any app, website, printed work or AI product, including commercial ones, under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). There is no API key, no fee, no verse limit and no permission to request. Keep the wording as published and credit Roots.

**[Download all 66 books](https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.1/roots-bible-2026.12.1.zip)** · [Browse the books](books/) · [Licence and credits](LICENSE.md) · [rootsbible.com](https://www.rootsbible.com/)

```json
{"book":"JHN","chapter":3,"verse":16,"text":"For God so loved the world, that he gave his only Son, that whoever believes in him should not perish but have eternal life."}
```

## Quick facts

| | |
| --- | --- |
| Name | Roots Bible |
| Language | English, present day |
| Scope | Whole Bible. 66 books, 1,189 chapters, 31,170 verse references |
| Translated from | Hebrew and Aramaic of the Leningrad Codex (Old Testament) and the SBL Greek New Testament |
| Licence | [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/), English translation text |
| Cost | Free |
| Commercial use | Allowed, including paid apps and printed books |
| Verse limit | None. Quote one verse or ship the whole Bible |
| Permission or API key | None needed |
| Formats | Per-book JSON, SQLite, JSON Lines, plain text, with SHA-256 checksums |
| Works offline | Yes. Bundle the files in your app |
| Current edition | 2026.12.1, December 2026 |
| Credit line | `Roots Bible · CC BY-ND 4.0` with a link to https://www.rootsbible.com/ |
| Corrections | [Public report form](https://www.rootsbible.com/contribute#suggest) and [public change log](https://www.rootsbible.com/changes) |

## Why build on Roots

**Present-day English with no licence desk.** The best-known modern translations are copyrighted. Their publishers cap how many verses you may quote and require an agreement before an app can carry the full text. The classic public-domain Bibles are free but written in the English of 1611 or 1901. Roots gives you a modern translation of the whole Bible that you can ship today.

**Commercial use is written into the licence.** Paid apps, subscriptions, printed books and ad-supported sites are all allowed. No royalties and no revenue share.

**Made for software.** One record per verse with four fields. The same text ships as JSON, SQLite, JSON Lines and plain text, and every file has a published SHA-256 hash so you can prove your copy is exact.

**Editions that stay put.** Each release is numbered and tagged. Pin one and it never changes under you. Upgrade only when you choose.

**No service to depend on.** No keys, no rate limits, no outage that breaks your app. Bundle the files, or read them over a public CDN.

**A translation that shows its work.** Every English phrase in Roots is tied to the Hebrew or Greek words it translates, and the reasons behind key choices are published in the [Roots app and site](https://www.rootsbible.com/how). Your users can check any verse for themselves.

**Familiar where it counts.** The Roots Charter keeps the lines people know by heart wherever they are faithful to the original, stays close to the Hebrew and Greek where meaning rests on a word, and uses plain English everywhere else.

**Corrected in public.** Anyone can report a verse. Every accepted change is listed with the wording before and after and the reason. Nothing changes by vote.

Roots is made in the open. Its first draft was made with AI from the Hebrew and Greek, it awaits qualified language and editorial review, and Roots shows who has checked each chapter.

## How Roots compares

| | Roots Bible | Public-domain classics such as KJV and ASV | Public-domain modern such as WEB and BSB | Copyrighted modern such as NIV, ESV, NLT, NASB, CSB and NKJV |
| --- | --- | --- | --- | --- |
| Present-day English | Yes | No | Yes | Yes |
| Full text in a free app without asking | Yes | Yes | Yes | No, a publisher licence is needed |
| Full text in a paid app without asking | Yes | Yes | Yes | No, a publisher licence is needed |
| Limit on verses quoted | None | None | None | Yes, set by each publisher |
| Fees or royalties | None | None | None | Often, by agreement |
| Credit required | Yes | No | No | Yes |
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

## Quick start

### Read a verse with no download

Every file is served by GitHub and by the jsDelivr CDN. Pin the edition tag so the text never changes under you.

```bash
curl -s https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.1/books/JHN.json
```

```js
const url = "https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.1/books/JHN.json";
const john = await (await fetch(url)).json();
const verse = john.find(v => v.chapter === 3 && v.verse === 16);
console.log(verse.text);
```

For production, bundle the files with your app. Then nothing depends on a network.

### Python

Run from the downloaded folder with Python 3.

```python
import json
from pathlib import Path

john = json.loads(Path("books/JHN.json").read_text(encoding="utf-8"))
print(next(v["text"] for v in john if (v["chapter"], v["verse"]) == (3, 16)))
```

### SQLite

`roots.sqlite` is in the download.

```sql
SELECT text FROM verses WHERE book = 'JHN' AND chapter = 3 AND verse = 16;
```

## The files

[manifest.json](manifest.json) lists the books in reading order with the SHA-256 hash of each file. Each book is a UTF-8 JSON array. The [download](https://github.com/MisterKaden/roots-bible-text/releases/download/v2026.12.1/roots-bible-2026.12.1.zip) adds SQLite, JSON Lines and plain text.

| File | Use |
| --- | --- |
| [books/GEN.json](books/GEN.json) to [books/REV.json](books/REV.json) | One book per file, 66 files |
| [manifest.json](manifest.json) | Book order, names, counts and hashes |
| `roots.sqlite` in the download | Query the indexed `verses` table. Use `books.position` for reading order |
| `roots.jsonl` in the download | Stream one verse record per line |
| `roots.txt` in the download | The English text alone, one nonempty verse per line |
| `SHA256SUMS` in the download | Verify the downloaded files |

Each record has four fields.

| Field | Type | Meaning |
| --- | --- | --- |
| `book` | string | Three-character book code, such as `GEN`, `PSA`, `JHN`, `REV` |
| `chapter` | integer | Chapter number |
| `verse` | integer | Verse number |
| `text` | string | The English text. Empty for the 15 references listed in `emptyReferences` |

### Check your import

Roots uses Hebrew Old Testament and Greek New Testament numbering. Check the mapping before aligning passages with another edition.

| Reference | Expected result |
| --- | --- |
| GEN 1:1 | `In the beginning God created the heavens and the earth.` |
| PSA 3:1 | The psalm heading has its own verse number |
| MAT 17:21 | The text is empty. Verse 22 keeps its number |
| JHN 3:16 | The JSON and SQLite lookups return identical text |

There are 1,189 chapters and 31,170 references. The 15 entries in `emptyReferences` are intentionally blank. Skip them in reading view without renumbering.

## For your AI coding assistant

Paste this instruction alongside the repository link.

> Use https://github.com/MisterKaden/roots-bible-text to add Roots Bible as a separate offline English translation. Read README.md, LICENSE.md and manifest.json first. Import the listed JSON files from one edition after checking their SHA-256 hashes. Use (book, chapter, verse) as the key. Keep text, punctuation, numbering and empty references exactly as supplied. Never generate or complete a verse. Keep study notes and AI responses separate. Add the credit, licence and edition in About. Test the four references above. Only upgrade when I choose a newer release.

## Questions people ask

**Which Bible translations are free to use in an app or on a website?**
Public-domain Bibles such as the King James Version, the American Standard Version, the World English Bible and the Berean Standard Bible can be used freely. Roots Bible is free to use under CC BY-ND 4.0, with credit and unchanged wording. Most other modern translations are copyrighted and need a licence from the publisher for full-text use.

**Can I use Roots Bible in a commercial or paid app?**
Yes. The licence allows commercial use of all or part of the translation. There are no fees or royalties.

**Is there a free Bible API with no key?**
Roots needs no API at all. Bundle the JSON or SQLite files, or fetch any book from the CDN address shown above. There is no key, account or rate limit of our own.

**Is Roots Bible in the public domain?**
No. Roots holds the copyright and licenses the English text to everyone under CC BY-ND 4.0. In practice you may copy, share, sell and display it freely. The one thing the licence does not allow is publishing a reworded version.

**Can I use Roots in an AI product, chatbot or retrieval system?**
Yes. You may store the text, search it and quote it word for word with credit. Keep generated text clearly apart from Scripture, and never let a model complete or rewrite a verse.

**How do I credit Roots?**
Show `Roots Bible · CC BY-ND 4.0` with links to https://www.rootsbible.com/ and the licence, once, in your About or credits screen. Add the edition number if you can.

**What is Roots translated from?**
The Old Testament is translated from the Hebrew and Aramaic of the Leningrad Codex, the oldest complete Hebrew Bible. The New Testament is translated from the SBL Greek New Testament. Roots is its own translation and is not a revision of another English Bible.

**Has it been reviewed?**
The first draft of all 66 books was made with AI from the Hebrew and Greek. AI then reread every chapter against the original, and the errors it found were fixed. The text awaits qualified language and editorial review. Roots shows who has checked each chapter, and anyone who reads Hebrew or Greek is welcome to [check a chapter](https://www.rootsbible.com/contribute).

**How do I report a wording problem?**
Use the [report form](https://www.rootsbible.com/contribute#suggest). Accepted changes appear in the [change log](https://www.rootsbible.com/changes) and in the next numbered edition.

**Does it include the Apocrypha?**
No. This edition has the 66 books of the Protestant canon.

## Credit

[Roots Bible](https://www.rootsbible.com/) · [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/) · 2026.12.1

Keep the [licence and source credits](LICENSE.md) with your copy. Only Roots publishes official revisions.

[Explore Roots](https://www.rootsbible.com/) · [How Roots is made](https://www.rootsbible.com/how) · [Report a correction](https://www.rootsbible.com/contribute#suggest)
