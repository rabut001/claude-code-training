# codex-403：Claude Certified Architect – Foundations（v1.2）の和訳を直す（b01〜b03 の残り10問のうち8問、1回目）

- 状態：完了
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
| 1 | 案のとおり | 変更後の英文から解説全体を訳し直した。すべての呼び出しに結果を返し、失敗したものにエラーと理由を付ける関係を明確にした。 |
| 2 | 案のとおり | 「同じ実行の中で先に返された」とし、実行より前の出来事と読めないようにした。 |
| 3 | 案のとおり | c.text を「同じ実行の中でほかのサブエージェントが先に見つけた内容」にした。 |
| 4 | 案のとおり | 指定の8欄を、用語集・申し送りの「情報統合」「情報統合サブエージェント」にそろえた。 |
| 5 | 案のとおり | 「情報統合の草案は」を主語にし、「具体的な調査結果の大半を落とし、テーマについて一般論を述べています」とした。 |
| 6 | 案のとおり | 解説の unattended run を用語集どおり「無人実行」にした。 |
| 7 | 案のとおり | 「いつ諦めるかの判断をモデルに頼る代わりに」にした。 |
| 8 | 案のとおり | 問題文の冒頭を「Claude Code のジョブを無人で実行しています」にした。 |
| 9 | 案のとおり | a.text を「6つの決まりを書いたテキストに、ツールの使用方法とコーディング規約の指針を追加する」にした。 |
| 10 | 案のとおり | 「ツール名だけを指定すると」にした。和訳チェックは「英文にない『だけ』『しか』」を1件検出するが、bare name の bare に対応する「だけ」であり、評価の追加ではないため残した。 |
| 11 | 案のとおり | 「Claude への指示の1つにすぎず、ツール呼び出しを何もブロックしないため」にした。only と no の意味を保った。 |
| 12 | 案のとおり | 「質問ごとに経路の異なる参照をたどれません」にした。 |
| 13 | 案のとおり | 「説明では、経路を途中で変えられる必要があります」にした。 |
| 14 | 案のとおり | 「ツールの古い結果を含めず」にし、古いものが結果だと明確にした。 |

英文についての申し送り（英文は直さない）：

- なし

実施・確認の記録：

- 開始時は指定の worktree・ブランチで、未コミットの変更はなかった。指定の `app/ccar-f-2612-batches` を `c82fb5ef` まで取り込み、取り込み後のスキルと指定の手順書を読み直した。
- 一覧の順に8問・14項目を修正し、各欄を英文と再照合した。全問の `ja.status` は `draft`。指定欄以外の和訳、`en`・正解・`supplement` などは変更していない。用語集の追加なし。英文の申し送りなし。
- バッチの所属は前の指示書 codex-402 と同じ。今回の対象は b01 が3問、b02 が3問、b03 が2問。表の行はすべて修正済み。各バッチの確認とコミットまで完了。
- `docker info` と `./dev translate check <指示書>` は Docker ソケットの接続権限エラーになったため、和訳チェックは許可された代替の `python3 tools/author_translate.py check` で行った。`./dev check` と `./dev py tools/check_ccar_f.py --exam ccar-f-2612 -q` はコンテナで実行できた。

| バッチ | 状態 | 今回の問題数（累計） | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | 確認・目安の外れ |
|---|---|---|---|---|---|
| b01 | 完了 | 3問（累計3問） | 0.706／0.555（差+27.1%） | 2/3／0/3（+67ポイント） | 累計3問の参考値。和訳チェックの指摘なし。`./dev check` は326件成功、検証・ビルド成功。計画確認はエラー0件。 |
| b02 | 完了 | 3問（累計6問） | 0.674／0.569（差+18.5%） | 4/6／2/6（+33ポイント） | 和訳チェックの指摘は #10 の1件。`./dev check` は326件成功、検証・ビルド成功。計画確認はエラー0件。 |
| b03 | 完了 | 2問（累計8問） | 0.628／0.543（差+15.8%） | 4/8／2/8（+25ポイント） | 和訳チェックの指摘は #10 の1件。`./dev check` は326件成功、検証・ビルド成功。計画確認はエラー0件。 |

- 各累計は10問未満の参考値。目安を外れたため、対象8問の全選択肢を英文と再照合した。正解が日本語で最長へ変わるのは 3.6-007 と 3.6-008 で、正解には原文のまま残す長いコマンド・フラグが含まれる。1.1-005・1.4-007 も識別子を多く含む。今回の選択肢の変更は 1.3-001 の訳語・時点の明確化と 3.6-008 の指示対象の明確化であり、正誤とも元の情報を保持した。長さを合わせるための追加・省略はせず、目安の外れを残した。
- `./dev check` の警告2件は作成中の試験の問題数、計画確認の警告16件は作成中の配分などに関するもの。エラーは0件。担当外のファイルは変更していない。
- 最終の差分確認で、8問すべてが指定欄だけの変更であり、`ja` 以外は取り込み時の `c82fb5ef` と同一であることを確認した。b01 は `e414791b`、b02 は `c666a9e6`、b03 はこの完了記録と同じコミット。push・公開・main へのマージはしていない。
