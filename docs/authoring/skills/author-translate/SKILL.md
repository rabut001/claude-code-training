---
name: author-translate
description: 自作の試験問題を、指示書に従って和訳する、または和訳を直す（Codex）。docs/tasks/codex-*-translate-*.md を実行するときに使う。
---

# 和訳（Codex）

渡されるもの：指示書のパス（例：`docs/tasks/codex-300-ccdv-p-translate-pilot.md`）。まだ手元になければ、`git show app/<試験ID>-batches:<指示書のパス>` で読む。

**指示書の「取り込むブランチ」（`app/<試験ID>-batches`）を取り込んでから、次を読む。** 取り込む前の手順書は古い。取り込み方は `docs/authoring/translation.md` の「7」の1と2にある。

1. 指示書
2. `docs/authoring/translation.md` の「7」（ほかの節は読まない）
3. `docs/translation-guide.md`
4. `docs/<試験ID>/review/translation-notes.md`
5. `docs/data-format.md` の「2-2」（ドロップダウンは「2-5」、「注意」があれば「2-6」も）

`docs/glossary.md` は、訳語を引くときに検索する。決まりは、この入口には書いていない。

会話が要約されたら、1〜4をもう一度読む。
