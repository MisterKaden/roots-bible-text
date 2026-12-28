# Changes

## 2026.12.2

**Breaking change to references. No wording changed.**

Roots is now numbered as English Bibles are (the King James versification). Edition 2026.12.1 followed the Hebrew numbering in the Old Testament and the Greek in the New, which put about two thousand verses at a different address from every mainstream English Bible.

- 1,971 Old Testament verses have a new chapter or verse number. Examples: `GEN 32:1` is now `GEN 31:55`, `JOL 3:1` is now `JOL 2:28`, `MAL 3:19` is now `MAL 4:1`. Joel has 3 chapters and Malachi 4.
- A psalm's title is verse `0` of its psalm, in all 116 titled psalms. Show it above verse 1 without a number. `PSA 51:1` now begins `Be gracious to me, O God`.
- Where English counts one verse and the earlier edition had two, the two texts are joined by a space (`1SA 20:42`, `NUM 26:1`, `1KI 22:43`, `1CH 12:4`, `3JN 1:14`, `REV 13:1`).
- Where English counts two verses and the earlier edition had one, the text is divided (`PSA 13:5` and `13:6`, `ISA 63:19` and `64:1`, `ACT 19:40` and `19:41`, `2CO 13:12` and `13:13`). `2CO 13:13` of the earlier edition is now `13:14`.
- `NEH 7:68` is a new empty reference: English Bibles number a verse there that the Hebrew text does not have. There are now 16 empty references.
- 31,218 records: 31,102 numbered verses and 116 titles. The earlier edition had 31,170.

[numbering.json](numbering.json) lists every reference of 2026.12.1 that moved, with its new address. Tags `v2026.12.1` and `v2026.12.1-3` are unchanged and keep working.

In `index.json`, `verses` is the last verse number of each chapter, and Psalms has `titles`, the chapters that open with a verse 0.

Tag `v2026.12.2-3` is the same text and numbering with USFM added: one USFM 3.0 file per book in [usfm/](usfm/), and all 66 in `roots-bible-2026.12.2-usfm.zip`. No wording changed.

Tag `v2026.12.2-2` is the same text and numbering with updated guides. Tags `v2026.12.2` and `v2026.12.2-2` are unchanged and keep working.

## 2026.12.1

The first edition. Tag `v2026.12.1-3` is the same text with the chapter files, index, schema and examples added.
