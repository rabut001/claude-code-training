"""tools/fetch_sources.py の索引のテスト（取得はしない）。

    python3 -m unittest discover -s tests
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import fetch_sources  # noqa: E402

DOC = """---
title: Sample
---
Intro text.

## Usage

```python
print("keep")
```

```go
// drop this
fmt.Println("x")
```

```bash
# not a heading
echo hi
```

### Details

More text.
"""


class LeanAndSections(unittest.TestCase):
    def test_lean_drops_only_listed_languages(self):
        lean = fetch_sources.lean_markdown(DOC)
        self.assertIn('print("keep")', lean)
        self.assertIn("echo hi", lean)
        self.assertNotIn("fmt.Println", lean)
        self.assertIn("(code example in go removed)", lean)

    def test_sections_ignore_hashes_inside_code(self):
        secs = fetch_sources.sections(fetch_sources.lean_markdown(DOC))
        titles = [t.strip() for _, _, _, t in secs]
        self.assertEqual(titles, ["(top)", "Usage", "Details"])
        # 範囲は途切れず、最後の行まで続く
        lean_lines = fetch_sources.lean_markdown(DOC).count("\n") + 1
        self.assertEqual(secs[-1][1], lean_lines)
        for (s1, e1, _, _), (s2, _, _, _) in zip(secs, secs[1:]):
            self.assertEqual(e1 + 1, s2)

    def test_pdf_pages(self):
        secs = fetch_sources.sections("Title page\nmore\n\fSecond page\ntext", pdf=True)
        self.assertEqual([t.split()[0] for _, _, _, t in secs], ["p.1", "p.2"])


if __name__ == "__main__":
    unittest.main()
