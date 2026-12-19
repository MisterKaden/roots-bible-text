// Read Roots Bible in Swift. Foundation only.
//
// In an app, add the `books` folder (or `roots.sqlite`) to your bundle and load it offline:
//
//     let folder = Bundle.main.resourceURL!
//     let john = try Roots.book("JHN", in: folder)
//
// Try it from a copy of the repository:
//
//     swift examples/swift/Roots.swift .
//
// Roots Bible · CC BY-ND 4.0 · https://www.rootsbible.com/

import Foundation

/// One verse. Every book file and chapter file is an array of these.
struct Verse: Codable, Hashable {
    /// Three-character USFM book code, such as "GEN", "PSA", "JHN".
    let book: String
    let chapter: Int
    let verse: Int
    /// The English text. Empty for the 15 references listed in `emptyReferences`.
    let text: String
}

enum Roots {
    /// Every verse of one book, in order. `folder` holds the `books` directory.
    static func book(_ id: String, in folder: URL) throws -> [Verse] {
        let file = folder.appendingPathComponent("books").appendingPathComponent("\(id).json")
        return try JSONDecoder().decode([Verse].self, from: Data(contentsOf: file))
    }

    /// Every verse of one chapter, in order. `folder` holds the `chapters` directory.
    static func chapter(_ id: String, _ chapter: Int, in folder: URL) throws -> [Verse] {
        let file = folder.appendingPathComponent("chapters").appendingPathComponent(id)
            .appendingPathComponent("\(chapter).json")
        return try JSONDecoder().decode([Verse].self, from: Data(contentsOf: file))
    }
}

let folder = URL(fileURLWithPath: CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : ".")
let john = try Roots.book("JHN", in: folder)
if let verse = john.first(where: { $0.chapter == 3 && $0.verse == 16 }) {
    print("John 3:16", verse.text)
}
let psalm = try Roots.chapter("PSA", 23, in: folder)
print("Psalm 23 has \(psalm.count) verses")
print("Roots Bible · CC BY-ND 4.0")
