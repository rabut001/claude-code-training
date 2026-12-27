# codex-403：Claude Certified Architect – Foundations（v1.2）の和訳を直す（b01〜b03 の残り10問のうち8問、1回目）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccar-f-2612`
- ブランチ：`content/ccar-f-2612-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex-ccar-f-2612`
- 取り込むブランチ：`app/ccar-f-2612-batches`
- 渡したときのコミット：`fd32e8d241312dde417e53f429376c805718d4de`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccar-f-2612/d1/ccarf2612-og-1.1-005.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.3-001.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.6-007.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.1-007.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.6-008.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.4-007.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.6-007.json
data/questions/ccar-f-2612/d1/ccarf2612-og-1.7-006.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。種類が「英文の変更」の行は、その欄の全部を訳し直す。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccarf2612-og-1.1-005` | explanation | 英文の変更 | 要修正 | Return a `tool_result` for every tool call, and mark a failed one with `is_error` and the reason, so the model can reason about what is missing. | （前の英文の訳） | すべてのツール呼び出しに `tool_result` を返し、失敗したものには `is_error` と理由を付けて、モデルが欠けているものについて推論できる状態にします。 |
| 2 | `ccarf2612-og-1.3-001` | question | 誤訳 | 要修正 | returned earlier in the run | その実行の前段階で返された | 「同じ実行の中で先に返された」。「その実行より前の段階」と読めないようにする |
| 3 | `ccarf2612-og-1.3-001` | c.text | 誤訳 | 要修正 | what the other subagents found earlier in the run | その実行の前段階でほかのサブエージェントが見つけた内容 | 同じ実行の中でほかのサブエージェントが先に見つけた内容 |
| 4 | `ccarf2612-og-1.3-001` | question、a.text、a.note、b.text、b.note、c.text、d.text、d.note | 訳語 | 要修正 | synthesis / synthesis subagent | 統合／統合サブエージェント | 情報統合／情報統合サブエージェント（用語集のとおり。申し送りの行も直した） |
| 5 | `ccarf2612-og-1.3-001` | question | 直訳調 | 任意 | the synthesis drafts leave out most of the specific findings … and discuss the topic in general terms | 統合の草案から、…大半が抜け落ちており、テーマについて一般論を述べています | 主語を「情報統合の草案は」にそろえる：「情報統合の草案は、…具体的な調査結果の大半を落とし、テーマについて一般論を述べています」 |
| 6 | `ccarf2612-og-3.6-007` | explanation | 訳語 | 要修正 | an unattended run | 人が付き添わない実行 | 無人実行（用語集のとおり） |
| 7 | `ccarf2612-og-3.6-007` | explanation | 直訳調 | 任意 | instead of relying on the model to decide when to give up | モデルがいつ諦めるかの判断に頼る代わりに | いつ諦めるかの判断をモデルに頼る代わりに |
| 8 | `ccarf2612-og-3.1-007` | question | 訳語 | 任意 | an unattended Claude Code job | 人が付き添わずに Claude Code のジョブを実行しています | Claude Code のジョブを無人で実行しています |
| 9 | `ccarf2612-og-3.6-008` | a.text | 直訳調 | 任意 | add guidance on tool use and coding conventions to the text beside the six rules | 6つの決まりに加えて、ツールの使用方法とコーディング規約の指針をそのテキストに追加する | 「そのテキスト」が何かを分かるようにする：「6つの決まりを書いたテキストに、ツールの使用方法とコーディング規約の指針を追加する」 |
| 10 | `ccarf2612-og-1.4-007` | b.note | 直訳調 | 任意 | A bare name in `disallowedTools` | `disallowedTools` に名前をそのまま指定すると | `disallowedTools` にツール名だけを指定すると（*bare* は、引数の条件が付かない名前のこと） |
| 11 | `ccarf2612-og-1.4-007` | d.note | 直訳調 | 任意 | The added context is only another instruction for Claude; it blocks no tool call | 追加されるコンテキストは Claude への指示がもう1つ増えるだけで、ツール呼び出しは何もブロックしないため | 追加されるコンテキストは、Claude への指示の1つにすぎず、ツール呼び出しを何もブロックしないため |
| 12 | `ccarf2612-og-1.6-007` | b.note | 直訳調 | 任意 | cannot follow references that lead along a different path for each question | 質問ごとに異なる経路へ導く参照をたどれません | 質問ごとに経路の異なる参照をたどれません |
| 13 | `ccarf2612-og-1.6-007` | c.note | 直訳調 | 任意 | explanations need a path that can change | 説明には変化できる経路が必要です | 説明では、経路を途中で変えられる必要があります |
| 14 | `ccarf2612-og-1.7-006` | explanation | 直訳調 | 任意 | without outdated tool results | 古いツールの結果を含めず | ツールの古い結果を含めず（「古いツール」と読めないようにする） |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |
| 11 | | |
| 12 | | |
| 13 | | |
| 14 | | |

英文についての申し送り（英文は直さない）：

- なし
