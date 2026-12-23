# Examples

Working code for Roots Bible. The Python and JavaScript files were run against edition 2026.12.2; the others against 2026.12.1. None needs a package installed.

| File | What it shows |
| --- | --- |
| [python/roots.py](python/roots.py) | A small reader for a local copy or the CDN. Reads references such as `John 3:16-18` |
| [python/rag_chunks.py](python/rag_chunks.py) | Passages with references, ready for search, embeddings or retrieval |
| [javascript/roots.mjs](javascript/roots.mjs) | The same reader for browsers, Node 18+, Deno and Bun |
| [javascript/demo.mjs](javascript/demo.mjs) | `node demo.mjs` prints John 3:16-17 |
| [typescript/roots.ts](typescript/roots.ts) | Types for the records and the index, with typed fetches |
| [swift/Roots.swift](swift/Roots.swift) | A `Codable` model and loaders for an iOS or macOS app |
| [sql/queries.sql](sql/queries.sql) | Lookups, passages and full-text search in `roots.sqlite` |
| [web/index.html](web/index.html) | A whole Bible reader in one HTML file, with no build step |

Run from the top of the repository:

```bash
python3 examples/python/roots.py .
```

```bash
node examples/javascript/demo.mjs .
```

```bash
swift examples/swift/Roots.swift .
```

Leave out the final `.` and the Python and JavaScript examples read from the CDN.

Show the credit wherever you show the text: Roots Bible · CC BY-ND 4.0.
