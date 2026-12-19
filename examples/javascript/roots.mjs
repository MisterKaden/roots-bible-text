// Read Roots Bible in a browser, Node 18+, Deno or Bun. No dependencies.
//
//   import { Roots } from "./roots.mjs";
//   const bible = await Roots.load();            // from the CDN
//   await bible.verse("JHN", 3, 16);             // the text of one verse
//   await bible.chapter("PSA", 23);              // an array of verse records
//   await bible.passage("John 3:16-18");         // records for a written reference
//
// Roots Bible · CC BY-ND 4.0 · https://www.rootsbible.com/

// Pinned to one edition, so the text never changes under you.
export const CDN = "https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.1-2";

// Names people write that differ from the name in index.json.
const ALIASES = { psalm: "PSA", "song of solomon": "SNG", revelations: "REV" };

export class Roots {
  constructor(source, index) {
    this.source = source;
    this.index = index;
    this.books = Object.fromEntries(index.books.map((book) => [book.id, book]));
    this.names = { ...Object.fromEntries(index.books.map((book) => [book.name.toLowerCase(), book.id])), ...ALIASES };
    this.cache = new Map();
  }

  // source is the CDN, or any address or path that serves a copy of the repository.
  static async load(source = CDN) {
    const base = String(source).replace(/\/$/, "");
    return new Roots(base, await read(`${base}/index.json`));
  }

  // Every verse record of one chapter, in order.
  async chapter(book, chapter) {
    if (!this.books[book] || chapter < 1 || chapter > this.books[book].chapters) {
      throw new RangeError(`no such chapter: ${book} ${chapter}`);
    }
    const key = `${book}/${chapter}`;
    if (!this.cache.has(key)) this.cache.set(key, read(`${this.source}/chapters/${key}.json`));
    return this.cache.get(key);
  }

  // The text of one verse. Empty for the references in index.emptyReferences.
  async verse(book, chapter, verse) {
    const record = (await this.chapter(book, chapter)).find((v) => v.verse === verse);
    if (!record) throw new RangeError(`no such verse: ${book} ${chapter}:${verse}`);
    return record.text;
  }

  // A readable reference, such as "John 3:16".
  reference(book, chapter, verse) {
    const name = this.books[book].name;
    return verse === undefined ? `${name} ${chapter}` : `${name} ${chapter}:${verse}`;
  }

  // "John 3:16", "JHN 3:16-18", "1 John 4:8" or "Psalm 23" to { book, chapter, first, last }.
  parse(reference) {
    const match = /^\s*(.+?)\s+(\d+)(?::(\d+)(?:\s*-\s*(\d+))?)?\s*$/.exec(reference);
    if (!match) throw new SyntaxError(`cannot read reference: ${reference}`);
    const [, name, chapterText, firstText, lastText] = match;
    const book = this.books[name.toUpperCase()] ? name.toUpperCase() : this.names[name.toLowerCase()];
    if (!book) throw new RangeError(`unknown book: ${name}`);
    const chapter = Number(chapterText);
    if (chapter < 1 || chapter > this.books[book].chapters) {
      throw new RangeError(`${this.books[book].name} has no chapter ${chapter}`);
    }
    const count = this.books[book].verses[chapter - 1];
    const first = firstText ? Number(firstText) : 1;
    const last = lastText ? Number(lastText) : firstText ? first : count;
    if (first < 1 || last < first || last > count) {
      throw new RangeError(`${this.reference(book, chapter)} has verses 1 to ${count}`);
    }
    return { book, chapter, first, last };
  }

  // The verse records for a written reference within one chapter.
  async passage(reference) {
    const { book, chapter, first, last } = this.parse(reference);
    return (await this.chapter(book, chapter)).filter((v) => v.verse >= first && v.verse <= last);
  }
}

async function read(address) {
  if (/^https?:/.test(address)) {
    const response = await fetch(address);
    if (!response.ok) throw new Error(`${response.status} for ${address}`);
    return response.json();
  }
  const { readFile } = await import("node:fs/promises");
  return JSON.parse(await readFile(address, "utf8"));
}
