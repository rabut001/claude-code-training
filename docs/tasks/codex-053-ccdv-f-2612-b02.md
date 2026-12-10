# codex-053：CCDV-F 2612 の問題を作る（b02：スキル 2.4 の残り6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

試作の6問（codex-050・051）は、ユーザーが作風を了承しました。これから量産に入ります。b02 は、スキル 2.4 の残りの6問です（b01 はスキル 2.1）。

試作のあとで決まったこと（どちらも作問ガイドと和訳のルールにあります）：

- **名前や値そのもので正誤を決めない**（作問ガイドの「3-2」）。誤りの選択肢に存在しない名前を作りません。計画にある名前だけを使います。
- **問題文を短くしようとして、文を不自然にしない。** 問題文の目安（30〜100語）を数語超えるのはかまいません。確認ツールの語数の警告は残してよく、作業メモに語数を書きます。

また、Codex の実行ルール（`.codex/rules/default.rules`）は `main` で管理するようになりました。`git merge --no-edit app/ccdv-f-2612-batches` で、このファイルも取り込まれます。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-2.4-004` | `plan/d2/ccdvf2612-og-2.4-004.json` | `ops-agent` | `code` | `symptom` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-2.4-005` | `plan/d2/ccdvf2612-og-2.4-005.json` | `support-chat` | `code` | `symptom` | 3 | `most-effective` |
| 3 | `ccdvf2612-og-2.4-006` | `plan/d2/ccdvf2612-og-2.4-006.json` | `data-pipeline` | `config` | `direct` | 2 | `best-approach` |
| 4 | `ccdvf2612-og-2.4-007` | `plan/d2/ccdvf2612-og-2.4-007.json` | `fintech-ops` | `code` | `tradeoff` | 2 | `best-approach` |
| 5 | `ccdvf2612-og-2.4-008` | `plan/d2/ccdvf2612-og-2.4-008.json` | `knowledge-assistant` | `request` | `direct` | 2 | `best-approach` |
| 6 | `ccdvf2612-og-2.4-009` | `plan/d2/ccdvf2612-og-2.4-009.json` | `ci-automation` | `error-log` | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccdv-f-2612/d2/`。どれも1つ選ぶ問題で、`subdomain` は `2.4 Integration Resilience` です。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/2.4.md`
- 正解の位置（a〜d）は、6問で偏らないようにします（試作の 2.4 は d・b・c でした）。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - `symptom` の3問（1・2・6）は、原因を問題文に書きません。1 は「差分は1つの JSON の断片」と書かない。2 は「SDK はストリームの中のエラーを再試行しない」と書かない。6 は、エラーコードの値は書くが、「支払いの上限に達した」とは書かない（計画の `avoid`）。
  - 2 では、SDK のエラークラスの名前を選択肢に書きません。問題文でも「529 の過負荷のときの SDK のエラークラス」のように説明します。
  - 4 の問題文に「期限切れ」「`expires_at`」と書きません。7日の設定と、約90日後に読むことを見せます。
  - API のエラーメッセージの文は引用しません。ステータス、`error.type`、6 の `error.details.error_code` だけを書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、問題文の語数、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccdvf2612-og-2.4-004` | | |
| 2 | `ccdvf2612-og-2.4-005` | | |
| 3 | `ccdvf2612-og-2.4-006` | | |
| 4 | `ccdvf2612-og-2.4-007` | | |
| 5 | `ccdvf2612-og-2.4-008` | | |
| 6 | `ccdvf2612-og-2.4-009` | | |

### 書きにくかった点、分かりにくかった点

（計画や作問ガイドで迷ったところを書く）
