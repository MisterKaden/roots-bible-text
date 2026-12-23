// Types for Roots Bible, and one typed fetch. Copy what you need.
//
// Roots Bible · CC BY-ND 4.0 · https://www.rootsbible.com/

/** One verse. Every book file, chapter file and line of roots.jsonl holds these. */
export interface Verse {
  /** Three-character USFM book code, such as "GEN", "PSA", "JHN", "1CO", "REV". */
  book: string;
  /** Chapter number, from 1. */
  chapter: number;
  /** Verse number, from 1, with no gaps inside a chapter. Verse 0 is a psalm's title. */
  verse: number;
  /** The English text. Empty for the references in `Index.emptyReferences`. */
  text: string;
}

/** One book in index.json. */
export interface Book {
  id: string;
  name: string;
  /** Reading order, 1 to 66. */
  position: number;
  testament: "OT" | "NT";
  chapters: number;
  /** Number of verses in each chapter. `verses[0]` is chapter 1. */
  verses: number[];
}

/** index.json */
export interface Index {
  title: string;
  language: string;
  edition: string;
  license: string;
  numbering: string;
  /** Path template, "books/{id}.json". */
  bookFile: string;
  /** Path template, "chapters/{id}/{chapter}.json". */
  chapterFile: string;
  /** References whose text is intentionally empty, written "MAT.17.21". */
  emptyReferences: string[];
  books: Book[];
}

/** Pinned to one edition, so the text never changes under you. */
export const CDN = "https://cdn.jsdelivr.net/gh/MisterKaden/roots-bible-text@v2026.12.1-3";

async function read<T>(path: string, base: string = CDN): Promise<T> {
  const response = await fetch(`${base}/${path}`);
  if (!response.ok) throw new Error(`${response.status} for ${path}`);
  return (await response.json()) as T;
}

export const loadIndex = (base?: string): Promise<Index> => read<Index>("index.json", base);

export const loadChapter = (book: string, chapter: number, base?: string): Promise<Verse[]> =>
  read<Verse[]>(`chapters/${book}/${chapter}.json`, base);

export const loadBook = (book: string, base?: string): Promise<Verse[]> =>
  read<Verse[]>(`books/${book}.json`, base);
