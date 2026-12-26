# Claude Certified Developer – Professional（`ccdv-p`）：レビュー h1b

- 見たコミット：1回目（④と深さ）は `34a7bab1`、2回目（1.3-002 だけ）は `9be5ca1e`。3回目の用紙（11問。`h1a` の4問も入れた）で、Codex の役を 3:29 のあとに動かす
- 日付：2026-12-26〜27
- 難しさの作り直し（`parallel.md` の「9」）。前のバッチの判定は使わず、1から数える

「深さ」は `review/depth.py` の判定（1は「読めば決まる」で、直す）。ほかの欄は、ほかのバッチと同じ。解く役は Codex だけ。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 深さ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.3-001 | レビュー待ち | — | — | — | OK | — | — | 3 | なし |
| ccdvp-og-1.3-002 | レビュー待ち | — | — | — | OK | — | — | 4（直す前は1） | 直した |
| ccdvp-og-1.3-003 | レビュー待ち | — | — | — | OK | — | — | 4 | なし |
| ccdvp-og-1.3-006 | レビュー待ち | — | — | — | OK | — | — | 3 | 直した |
| ccdvp-og-1.3-007 | レビュー待ち | — | — | — | OK | — | — | 4 | なし |
| ccdvp-og-1.4-001 | レビュー待ち | — | — | — | OK | — | — | 4 | なし |
| ccdvp-og-1.4-004 | レビュー待ち | — | — | — | OK | — | — | 4 | 直した |

- 「この試験らしさ」（`exam.md` の「11」）は、どの問題も7項目が「はい」
- 深さの確かめで、混ぜた公式6問の平均は1.7〜2.0。作り直した問題は、`h1a` が平均3.0、`h1b` が平均3.7（直したあと）

## ccdvp-og-1.3-001

- 決め手："These risks differ from set to set, and the failed sets share no contract type or size."

## ccdvp-og-1.3-002

- 決め手："it matches only on days when no response contains a `compaction` block"
- 指摘：深さの確かめで1。問題文が `usage.iterations` の中身を見せていた → story：証拠を「差が出るのは、圧縮のあった日だけ」に替えた。直したあとは4
- ④ 軽い注意「圧縮のない応答に `usage.iterations` があるか」 → none：どの応答にもある（S47）

## ccdvp-og-1.3-003

- 決め手："returns a short version as `additionalContext`, but Claude's context still holds the full result"

## ccdvp-og-1.3-006

- 決め手："`cache_creation_input_tokens` and `cache_read_input_tokens` are both 0" と、直接送ると書き込みが出ること
- 指摘：④ 軽い注意「"batch" が Message Batches API とも読める」 → wording：直した

## ccdvp-og-1.3-007

- 決め手："Sessions started directly with the reviewer follow the new `system`" と "The lead agents themselves have not been updated since before the change."

## ccdvp-og-1.4-001

- 決め手："the blocks hold correct order numbers and nothing else" と、`output_tokens` が `max_tokens` よりずっと小さいこと

## ccdvp-og-1.4-004

- 決め手：同じ会話の `view` は返り、新しい会話の `view` は空で、`delete` がないこと
- 指摘：④ 軽い注意「正解と誤り a の "a store for each customer" が紛れる」 → wording：直した
