# codex-085：CCDV-F 2612 の問題を直す（ユーザーの作風の確認の2回目の直し：4.2-009）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く
- 回：2回目の直し

## 背景

`codex-084` で直した 4.2-009 を再レビューしました（`docs/ccdv-f-2612/review/user-fix1.md`）。全文では意図どおりに解かれましたが、選択肢だけで解いたとき、正解の C にだけある「while still giving reviewers the findings that support each diagnosis」が当てる理由の一部になりました。問題文の細部を正解の選択肢にだけ並べない決まり（`plan/README.md`）に合わせて、C の文だけを直します。2.2-007 は合格したので直しません。

## やること

| 順 | 問題ID | 直すこと |
|---|---|---|
| 1 | `ccdvf2612-og-4.2-009` | `review/user-fix1.md` の「ccdvf2612-og-4.2-009（直す、2回目）」 |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- C から、レビュー担当と所見に触れる部分を外します。記録にある例の文は目安で、そのとおりでなくてかまいません。A・B・D、問題文、正解の位置は変えません。
- 4つの選択肢の長さと文体をそろえます。C の `note` は、直した文に合わせて必要なところだけ直します。
- 直したら、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（直したこと、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccdvf2612-og-4.2-009` | | |
