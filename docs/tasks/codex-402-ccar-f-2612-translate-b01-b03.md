# codex-402：Claude Certified Architect – Foundations（v1.2）の和訳（b01〜b03 の残り10問）

- 状態：作業中
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccar-f-2612`
- ブランチ：`content/ccar-f-2612-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex-ccar-f-2612`
- 取り込むブランチ：`app/ccar-f-2612-batches`
- 渡したときのコミット：`e02d4814d7b91a4efec8aa0129327c83d495c755`
- 最初の1回だけ：なし（ブランチは作ってある）

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccar-f-2612/d3/ccarf2612-og-3.1-007.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.6-007.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.6-008.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.6-009.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.1-005.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.3-001.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.4-007.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.5-005.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.6-007.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.7-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：b01 は 3.1-007〜3.6-009 の4問、b02 は 1.1-005〜1.4-007 の3問、b03 は 1.5-005〜1.7-006 の3問
- 足してほしい訳語（`docs/glossary.md`）：なし
- 気をつけること：なし（`docs/ccar-f-2612/review/translation-notes.md` の「1」「2」を見る）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| b01（4問） | 完了 | 4問（累計4問） | 0.671／0.596（差+12.6%） | 2/4／0/4（+50ポイント） | 累計4問の参考値。目安の外れを受け、全選択肢を英文と再照合した。正解に長いコマンドやフラグが多く、英語のまま残す部分の影響が大きい。意味の追加・省略で長さは調整していない。新しい訳語・英文の申し送りなし。 |
| b02（3問） | 完了 | 3問（累計7問） | 0.657／0.588（差+11.7%） | 4/7／2/7（+29ポイント） | 累計7問の参考値。全選択肢を再照合し、主語・目的語・条件の密度を確認した。b01 のコマンド・フラグと、1.1-005・1.4-007 の識別子をそのまま残す影響があるため、意味を変える長さの調整はしていない。coordinator は用語集の「調整役」、サブエージェント名 synthesis は申し送りの「統合」を使用。新しい訳語なし。 |
| b03（3問） | | | | | |

英文についての申し送り（英文は直さない）：

- 1.1-005 の解説は、`every tool call's result, failures included` に `marked is_error with the reason` がかかり、成功した結果にも `is_error` を付けると読める余地がある。選択肢 a とその note は失敗時の扱いを述べている。和訳ではこの修飾関係を変えず、英文も変更していない。
