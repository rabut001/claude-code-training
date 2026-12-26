# Claude Certified Developer – Professional（`ccdv-p`）：レビュー h1a

- 見たコミット：1回目（④と深さ）は `d9e15f42`、2回目（1.1-001 だけ。用紙は `h1b` の2回目）は `f9fab11d`。Codex の役は、`h1b` の3回目の用紙にまとめて、3:29 のあとに動かす
- 日付：2026-12-26〜27
- 難しさの作り直し（`parallel.md` の「9」）。前のバッチの判定は使わず、1から数える

「深さ」は `review/depth.py` の判定（1は「読めば決まる」で、直す）。ほかの欄は、ほかのバッチと同じ。解く役は Codex だけ。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 深さ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.1-001 | レビュー待ち | — | — | — | OK | — | — | 2 | 直した |
| ccdvp-og-1.1-003 | レビュー待ち | — | — | — | OK | — | — | 4 | 直した |
| ccdvp-og-1.1-004 | レビュー待ち | — | — | — | OK | — | — | 2 | なし |
| ccdvp-og-1.1-007 | レビュー待ち | — | — | — | OK | — | — | 4 | なし |

- 「この試験らしさ」（`exam.md` の「11」）は、どの問題も7項目が「はい」
- 深さの確かめで、混ぜた公式6問の平均は1.7〜2.0。作り直した問題は、`h1a` が平均3.0、`h1b` が平均3.7（直したあと）

## ccdvp-og-1.1-001

- 決め手："each `Agent` result comes back within moments, with `status` set to `async_launched`" と "Several turns later, the main agent quotes detailed findings"
- 指摘：④（1・2回目とも）「前面で動かせば、今のコードのままで直る。ふさぐ事実がない」 → story：利用者が、その間も主のエージェントと会話を続ける、という事実を1つ足した。直したあとの④は合格、深さは2のまま

## ccdvp-og-1.1-003

- 決め手："calls to an MCP tool that notifies readers wait for the reviewer, but its `Edit` calls run at once" と、2つの権限のモード
- 指摘：④ 軽い注意「承認する人の "editor" が、編集ソフトとも読める」 → wording："reviewer" に直した

## ccdvp-og-1.1-004

- 決め手："a few child threads as `running` and many, all for closed categories, as `idle`"

## ccdvp-og-1.1-007

- 決め手："traces show ordinary subagents that report only to the main agent" と "Their `tools` are `Read`, `Grep`, and `Bash`"
- 割り当ての案（エージェントチームが正解）は、原文と合わなかった。チームのメンバーは対話のセッションでだけ起動し、SDK では起動しない（S131）。名前と `SendMessage` を持つサブエージェントどうしは送り合える（S131、S147）ので、正解を替えた
