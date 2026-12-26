# codex-265：Claude Certified Developer – Professional の和訳（pilot、作り直した7問）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`9089946e211e984b684469dbbf9ba9f0ab0985a6`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.1-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-002.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：pilot の1つだけ（7問）
- 7問とも、`codex-263` で訳した英文とは別の話に作り直した。前の訳は使わずに、新しく訳す
- 足してほしい訳語（`docs/glossary.md`）：次の表

| 英語 | 訳語 | メモ |
|---|---|---|
| backpressure | バックプレッシャー | |
| hybrid search | ハイブリッド検索 | |
| agentic search | エージェント型検索 | 公式の日本語版ガイドに合わせる |
| failover | フェイルオーバー | *fallback*（フォールバック）と区別する |
| gateway | ゲートウェイ | |
| autoscaler | オートスケーラー | |

- 気をつけること：なし（どの回でも同じことと、問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| pilot | | | | | |

英文についての申し送り（英文は直さない）：

- なし
