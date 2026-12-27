# Claude Certified Developer – Professional（`ccdv-p`）：レビュー h1a

- 見たコミット：1回目（④と深さ）は `d9e15f42`、2回目（1.1-001 だけ。用紙は `h1b` の2回目）は `f9fab11d`。Codex の役は、`h1b` の3回目の用紙（`9be5ca1e`）で見た。直した 1.1-001 は、5回目の用紙（`bd947477`）で全部の役が見た（⑤を除く）
- 回の番号：`verdicts.json` は前の版より小さい回を書けないので、前の版の続きの番号にした（ほかの本と同じ）。`h1a` の3回目は `h1b` の5回目の用紙、`h1a` の2回目の Codex の役は `h1b` の3回目の用紙で見た
- 日付：2026-12-26〜27
- 難しさの作り直し（`parallel.md` の「9」）。前のバッチの判定は使わず、1から数える

「深さ」は `review/depth.py` の判定（1は「読めば決まる」で、直す）。ほかの欄は、ほかのバッチと同じ。解く役は Codex だけ。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 深さ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|---|
| ccdvp-og-1.1-001 | pass | 3 | ○（5） | 1回目 当（shape）→ 直して 外（principle） | OK | OK | OK | 4（直す前は2） | 直した |
| ccdvp-og-1.1-003 | pass | 2 | ○（4） | 当（principle） | OK | OK | OK | 4 | 直した |
| ccdvp-og-1.1-004 | pass | 2 | ○（5） | 当（principle） | OK | OK | OK | 2 | なし |
| ccdvp-og-1.1-007 | pass | 2 | ○（4） | 外（shape） | OK | OK | OK | 4 | なし |

- 「この試験らしさ」（`exam.md` の「11」）は、どの問題も7項目が「はい」
- 深さの確かめで、混ぜた公式6問の平均は1.7〜2.0。作り直した問題は、`h1a` が平均3.0、`h1b` が平均3.7（直したあと）

## ccdvp-og-1.1-001

- 決め手："each `Agent` result comes back within moments, with `status` set to `async_launched`" と "Several turns later, the main agent quotes detailed findings"
- 指摘：④（1・2回目とも）「前面で動かせば、今のコードのままで直る。ふさぐ事実がない」 → story：利用者が、その間も主のエージェントと会話を続ける、という事実を1つ足した。直したあとの④は合格、深さは2のまま
- 指摘：②（3回目の用紙）`shape`：正解だけが、報告の入る欄の名前まで言っていた → 選択肢 a と c の形をそろえた（欄の名前は note に残した）。直したあとは②が外れ、深さは4

## ccdvp-og-1.1-003

- 決め手："calls to an MCP tool that notifies readers wait for the reviewer, but its `Edit` calls run at once" と、2つの権限のモード
- 指摘：④ 軽い注意「承認する人の "editor" が、編集ソフトとも読める」 → wording："reviewer" に直した

## ccdvp-og-1.1-004

- 決め手："a few child threads as `running` and many, all for closed categories, as `idle`"
- 確認してほしい点：深さは2（11問でいちばん低い）で、「しまうと数から外れる」は、1文ではなく S95 と S101 の記述から導いた。難しさと根拠は、これでよいですか。

## ccdvp-og-1.1-007

- 決め手："traces show ordinary subagents that report only to the main agent" と "Their `tools` are `Read`, `Grep`, and `Bash`"
- 割り当ての案（エージェントチームが正解）は、原文と合わなかった。チームのメンバーは対話のセッションでだけ起動し、SDK では起動しない（S131）。名前と `SendMessage` を持つサブエージェントどうしは送り合える（S131、S147）ので、正解を替えた
- 確認してほしい点：判定役が「難しい」とした問題です。サブエージェントどうしのやり取りの仕組みを知らないと解けません。難しすぎませんか。
