# Roots Bible data packages

The public GitHub release remains the canonical distribution. Registry packages are not yet published. Build the same English Scripture text for offline apps using Python and npm installed locally:

```bash
python3 scripts/package_data.py dist
```

The builder runs the repository and USFM validation first and checks every copied data file and licence inside each archive. It produces an npm tarball and a Python wheel without any network access. Neither includes the Roots app or study notes.

## JavaScript / Node

Install directly from the public GitHub repository, pinned to the package manifest commit (no npm registry account or Roots API key is needed):

```bash
npm install github:MisterKaden/roots-bible-text#1ea5f2222a8c66e1b8b22ab4c41906bfd76ca26f
```

This is a GitHub source installation, not a published npm registry package. Or install the locally built tarball:

```bash
npm install ./dist/roots-bible-text-2026.12.2.tgz
```

```js
const john3 = require("roots-bible-text/chapters/JHN/3.json");
console.log(john3.find(row => row.verse === 16).text);
```

## Python

Install directly from the public GitHub repository, pinned to the same data package commit:

```bash
python -m pip install 'roots-bible-text @ git+https://github.com/MisterKaden/roots-bible-text.git@1ea5f2222a8c66e1b8b22ab4c41906bfd76ca26f'
```

This is a GitHub source build, not a published PyPI package. It requires Git, Python and the declared Python build dependencies. Or install the locally built wheel:

```bash
python -m pip install ./dist/roots_bible_text-2026.12.2-py3-none-any.whl
```

```python
import json
from importlib.resources import files

chapter = files("roots_bible_text").joinpath("data", "chapters", "JHN", "3.json")
print(next(v["text"] for v in json.loads(chapter.read_text(encoding="utf-8")) if v["verse"] == 16))
```

Both contain the book and chapter JSON, edition manifest, machine-readable translation metadata, numbering map, USFM and licence. Preserve the wording, numbering and credit. See [LICENSE.md](LICENSE.md) for scope and conditions. Registry publication requires availability of the name and authenticated publisher accounts; the build script never uploads or publishes.
