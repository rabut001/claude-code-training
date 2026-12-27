# Claude Certified Developer – Professional（`ccdv-p`）：レビュー h1b

- 見たコミット：1回目（④と深さ）は `34a7bab1`、2回目（1.3-002 だけ）は `9be5ca1e`。3回目（11問。`h1a` の4問も入れた）は `9be5ca1e`、5回目（1.1-001、1.3-002・007、1.4-001）は `bd947477`、6回目（1.3-002・007、1.4-001 の②と深さだけ）は `1b793413`
- 回の番号：`verdicts.json` は前の版より小さい回を書けないので、前の版の続きの番号にした（ほかの本と同じ）。`h1a` の3回目は `h1b` の5回目の用紙、`h1a` の2回目の Codex の役は `h1b` の3回目の用紙で見た
- 日付：2026-12-26〜27
- 難しさの作り直し（`parallel.md` の「9」）。前のバッチの判定は使わず、1から数える

「深さ」は `review/depth.py` の判定（1は「読めば決まる」で、直す）。ほかの欄は、ほかのバッチと同じ。解く役は Codex だけ。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 深さ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.3-001 | pass | 3 | ○（5） | 外（shape） | OK | none | OK | 3 | なし |
| ccdvp-og-1.3-002 | **fix**（扱いはユーザーに確認中） | 6 | ○（5） | 当（shape。3回とも） | OK | OK | none | 4（はじめは1） | 2回直しても `shape` が残る |
| ccdvp-og-1.3-003 | pass | 3 | ○（5） | 外（shape） | OK | OK | OK | 4 | なし |
| ccdvp-og-1.3-006 | pass | 4 | ○（5） | 外（guess） | OK | OK | 直した | 3 | 直した |
| ccdvp-og-1.3-007 | pass | 6 | ○（4） | 当（shape）2回 → 直して 外（shape） | OK | OK | OK | 4 | 直した |
| ccdvp-og-1.4-001 | **fix**（扱いはユーザーに確認中） | 6 | ○（5） | 当（shape。3回とも） | OK | OK | 直した | 4 | 2回直しても `shape` が残る |
| ccdvp-og-1.4-004 | pass | 5 | ○（5） | 当（principle） | OK | OK | OK | 4 | 直した |

- 「この試験らしさ」（`exam.md` の「11」）は、どの問題も7項目が「はい」
- 深さの確かめで、混ぜた公式6問の平均は1.7〜2.0。作り直した問題は、`h1a` が平均3.0、`h1b` が平均3.7（直したあと）

## ccdvp-og-1.3-001

- 決め手："These risks differ from set to set, and the failed sets share no contract type or size."
- 指摘：③ `simpler_fix`・`follows`「いまの話題ごとの呼び出しを残し、足りない所を調べる適応的な段を足せばよい」 → none：入力ごとに呼び出しを決めて割り振るので、正解と同じ型。問うていることは変わらない

## ccdvp-og-1.3-002

- 決め手："it matches only on days when no response contains a `compaction` block"
- 指摘：深さの確かめで1。問題文が `usage.iterations` の中身を見せていた → story：証拠を「差が出るのは、圧縮のあった日だけ」に替えた。直したあとは4
- ④ 軽い注意「圧縮のない応答に `usage.iterations` があるか」 → none：どの応答にもある（S47）
- 指摘：⑤ `missing`「workflow は圧縮を使わない」が英文にない → 問題文に戻した
- 指摘：② `shape`（3・5・6回目）。1回目の直し：正解も「足す」形にした（合計は同じ。S47）。2回目の直し：誤り a と d の言い方をそろえた。**それでも残った**（理由は「段ごとの記録を使う形だから」）
- 指摘：⑤ `leak`（b の `usage.iterations`） → none：正解の選択肢がその名前を言うのは避けられない
- 確認してほしい点：圧縮の費用が、使用量のどこに出るかを問います。細かすぎませんか。正解だけ書き方が違って見え、選択肢だけで当たりやすい問題です。

## ccdvp-og-1.3-003

- 決め手："returns a short version as `additionalContext`, but Claude's context still holds the full result"

## ccdvp-og-1.3-006

- 決め手："`cache_creation_input_tokens` and `cache_read_input_tokens` are both 0" と、直接送ると書き込みが出ること
- 指摘：④ 軽い注意「"batch" が Message Batches API とも読める」 → wording：直した
- 指摘：⑤ `new_fact`「書き込みが0になるのは、区切りが届かない時だけ」は言い切りが強い（全部を読めた時も0） → wording：「書き込みも読み取りもない」に直した

## ccdvp-og-1.3-007

- 決め手："Sessions started directly with the reviewer follow the new `system`" と "The lead agents themselves have not been updated since before the change."
- 指摘：② `shape`（3・5回目） → 4つの選択肢の形をそろえ、次に誤り a と c にねらいを書いた。6回目は外れ（選んだのは c）

## ccdvp-og-1.4-001

- 決め手："the blocks hold correct order numbers and nothing else" と、`output_tokens` が `max_tokens` よりずっと小さいこと
- 指摘：② `shape`（3・5・6回目）。1回目の直し：a と d を対の形にした。2回目の直し：a を長く、もっともらしくした。**それでも残った**（理由は「要約の中身が変わったことを、いちばんはっきり説明するから」）
- 指摘：⑤ `leak`（b が `max_tokens` が要約に効くことを言う） → 「要約の上限」に直した

## ccdvp-og-1.4-004

- 決め手：同じ会話の `view` は返り、新しい会話の `view` は空で、`delete` がないこと
- 指摘：④ 軽い注意「正解と誤り a の "a store for each customer" が紛れる」 → wording：直した
- 確認してほしい点：CCDV-F 寄りと判定されましたが、「細かい内容で決まるのではない」として残しました。残してよいですか。
