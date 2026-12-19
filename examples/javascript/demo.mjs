// node demo.mjs                      reads from the CDN
// node demo.mjs path/to/repository   reads a local copy
import { Roots } from "./roots.mjs";

const bible = await Roots.load(process.argv[2]);
for (const v of await bible.passage("John 3:16-17")) {
  console.log(bible.reference(v.book, v.chapter, v.verse), v.text);
}
console.log(`Roots Bible · CC BY-ND 4.0 · ${bible.index.edition}`);
