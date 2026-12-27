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


class Chunks(unittest.TestCase):
    def setUp(self):
        self._max = fetch_sources.CHUNK_MAX
        fetch_sources.CHUNK_MAX = 60  # 小さくして分け方を確かめる

    def tearDown(self):
        fetch_sources.CHUNK_MAX = self._max

    def test_ranges_cover_every_line_once(self):
        text = fetch_sources.lean_markdown(DOC + "\n## Next\n\n" + "word " * 40 + "\n\n" + "more " * 40 + "\n")
        parts = fetch_sources.chunks(text)
        self.assertEqual(parts[0][0], 1)
        self.assertEqual(parts[-1][1], text.count("\n") + 1)
        for a, b in zip(parts, parts[1:]):
            self.assertEqual(a[1] + 1, b[0])
        self.assertGreater(len(parts), 2)

    def test_small_sections_are_packed(self):
        fetch_sources.CHUNK_MAX = 10_000
        parts = fetch_sources.chunks(fetch_sources.lean_markdown(DOC))
        self.assertEqual(len(parts), 1)
        self.assertEqual(parts[0][2], ["(top)", "Usage"])


class Exceptions(unittest.TestCase):
    def test_read_exceptions(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "sources.md"
            path.write_text("| S12 | 通読 | 理由 |\n| S13 | 分割 | 理由 |\n| S14 | Claude Code | x |\n", encoding="utf-8")
            self.assertEqual(fetch_sources.read_exceptions(path), {"S12": "通読", "S13": "分割"})

    def test_three_digit_numbers(self):
        """資料が99件を超える試験のために、番号は3桁（S100 など）も使える。"""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "sources.md"
            path.write_text("| S99 | 資料A | https://example.com/a.md | 種類 | 1.1 |\n"
                            "| S100 | 資料B | https://example.com/b.md | 種類 | 1.2 |\n"
                            "| S101 | 分割 | 理由 |\n", encoding="utf-8")
            self.assertEqual([r["id"] for r in fetch_sources.read_register(path)], ["S99", "S100"])
            self.assertEqual(fetch_sources.read_exceptions(path), {"S101": "分割"})
            self.assertEqual(fetch_sources.CITE_RE.findall("S10、S100（2）"), ["S10", "S100"])

    def test_skills_index_reads_only_the_skill_table(self):
        """番号だけの行（「ガイドだけの言葉」の表など）は、スキルの資料として読まない。"""
        import tempfile
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "docs" / "zz" / "sources.md"
            path.parent.mkdir(parents=True)
            path.write_text("| 5.1 Conversation context | S12, **S15** |\n| 5.2 Escalation | ガイドだけ |\n"
                            "| 5.1 | sliding windows | 近い資料：S73 |\n", encoding="utf-8")
            with mock.patch.object(fetch_sources, "ROOT", Path(d)):
                text = fetch_sources.skills_index("zz")
        self.assertIn("- **5.1**：S12、S15\n", text)


if __name__ == "__main__":
    unittest.main()
