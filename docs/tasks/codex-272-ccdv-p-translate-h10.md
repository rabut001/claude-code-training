# codex-272：Claude Certified Developer – Professional の和訳（h10 の3問と、Recall@k の直し2問）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`7a77ec2f8c4aaabcf7319cd41b5fc0e4b85af546`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-006.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-005.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-001.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（h10-1）
- **2.4-001 と 2.4-003 は、訳し直さない。** 「再現率@150」「再現率@k」などを「Recall@150」「Recall@k」に替えるだけ（すべての欄。前後の助詞と空白は整える）。ほかの文は変えない
- 2.4-006、4.2-005、6.2-001 は、同じ問題ID で、いちから作り直した。前の訳は使わず、全部の欄を訳す
- 足してほしい訳語（`docs/glossary.md`）：次の表

| 英語 | 訳語 | メモ |
|---|---|---|
| recall@k | Recall@k | 訳さない（ユーザー）。recall@10 は「Recall@10」。単独の recall は「再現率」 |
| toolset | ツールセット | MCP コネクターの設定 |

- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| h10-1 | | | | | |

英文についての申し送り（英文は直さない）：

- なし
