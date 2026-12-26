# codex-<番号>：<試験名> の和訳（<範囲>）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`<試験ID>`
- ブランチ：`content/<試験ID>-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/<試験ID>-batches`
- 渡したときのコミット：`<コミット>`
- 最初の1回だけ：<ブランチがまだなければ `git switch -c content/<試験ID>-translate app/<試験ID>-batches`。あれば「なし」>

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/<試験ID>/<分野>/<問題ID>.json
data/doc-gaps/<試験ID>/<差のID>.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：<例：b01 は 1.1-001〜006、b02 は 1.2-001〜005>
- 足してほしい訳語（`docs/glossary.md`）：<表か「なし」。CCDV-P の最初の指示書では、`docs/tasks/claude-005-authoring-process/approval-3-2.md` の「5」のとおりに、`docs/tasks/claude-005-authoring-process/translation-guide-candidates.md` の「3」の表を写す>
- 気をつけること：<問題ID と中身か「なし」。どの回でも同じことは `docs/<試験ID>/review/translation-notes.md` に書く>

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| <バッチ> | | | | | |

英文についての申し送り（英文は直さない）：

- なし
