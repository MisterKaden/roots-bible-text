-- Queries for roots.sqlite, from the release download.
--
--   sqlite3 roots.sqlite < queries.sql
--
-- Two tables:
--   books(position INTEGER PRIMARY KEY, id TEXT, name TEXT)
--   verses(book TEXT, chapter INTEGER, verse INTEGER, text TEXT, PRIMARY KEY(book, chapter, verse))
--
-- Roots Bible · CC BY-ND 4.0 · https://www.rootsbible.com/

-- One verse.
SELECT text FROM verses WHERE book = 'JHN' AND chapter = 3 AND verse = 16;

-- A passage, with a readable reference.
SELECT b.name || ' ' || v.chapter || ':' || v.verse AS reference, v.text
FROM verses v JOIN books b ON b.id = v.book
WHERE v.book = 'PSA' AND v.chapter = 23
ORDER BY v.verse;

-- The books in reading order, with their chapter counts.
SELECT b.position, b.id, b.name, MAX(v.chapter) AS chapters
FROM books b JOIN verses v ON v.book = b.id
GROUP BY b.id ORDER BY b.position;

-- A plain word search, in reading order. Skip the intentionally empty references.
SELECT b.name || ' ' || v.chapter || ':' || v.verse AS reference, v.text
FROM verses v JOIN books b ON b.id = v.book
WHERE v.text <> '' AND v.text LIKE '%living water%'
ORDER BY b.position, v.chapter, v.verse;

-- Fast full-text search. Run the two statements below once on your own copy, then query.
-- CREATE VIRTUAL TABLE search USING fts5(book UNINDEXED, chapter UNINDEXED, verse UNINDEXED, text);
-- INSERT INTO search SELECT book, chapter, verse, text FROM verses WHERE text <> '';
-- SELECT book, chapter, verse, text FROM search WHERE search MATCH 'shepherd' ORDER BY rank LIMIT 10;
