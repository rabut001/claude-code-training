"""tools/sections.py のテスト。サブエージェントの定義に書いたコマンドが、本物の手順書で動くことも確かめる。"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import sections  # noqa: E402

DOC = """# 題

前書き

## 1. 一

a

```
## 2. 見出しではない
```

## 5. 五

### 5-1. 五の一

b

### 5-2. 五の二

c

## 6. 六

d
"""


class SectionsTest(unittest.TestCase):
    def test_picks_only_named_sections(self):
        got = sections.pick(DOC, ["1", "5-2"])
        for want in ("前書き", "a\n", "見出しではない", "五の二", "c\n"):
            self.assertIn(want, got)
        for other in ("五の一", "## 5. 五", "六"):
            self.assertNotIn(other, got)

    def test_parent_includes_children_but_not_the_next_section(self):
        got = sections.pick(DOC, ["5"])
        self.assertIn("五の一", got)
        self.assertIn("五の二", got)
        self.assertNotIn("六", got)

    def test_unknown_section_is_an_error(self):
        with self.assertRaises(SystemExit) as e:
            sections.pick(DOC, ["2"])  # コードの囲みの中は数えない
        self.assertIn("ある節：1、5、5-1、5-2、6", str(e.exception))

    def test_commands_in_agent_definitions_work(self):
        found = 0
        for f in sorted((ROOT / ".claude/agents").glob("*.md")):
            for doc, nums in re.findall(r"\./dev sections (docs/authoring/\S+\.md)((?: [0-9]+(?:-[0-9]+)*)+)", f.read_text(encoding="utf-8")):
                sections.pick((ROOT / doc).read_text(encoding="utf-8"), nums.split())
                found += 1
        self.assertGreater(found, 0)


if __name__ == "__main__":
    unittest.main()
