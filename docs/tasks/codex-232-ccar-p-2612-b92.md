# codex-232：CCAR-P 2612 の問題を作る（b92：スキル 6.3）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d6`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d6` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-6.3-001` | `plan/d6/ccarp2612-og-6.3-001.json` | single | `public-sector` | `handoff` | `tradeoff` | 3 | `missing-element` |
| 2 | `ccarp2612-og-6.3-002` | `plan/d6/ccarp2612-og-6.3-002.json` | single | `insurance` | `config` | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarp2612-og-6.3-003` | `plan/d6/ccarp2612-og-6.3-003.json` | single | `it-ops` | `incident` | `symptom` | 2 | `root-cause` |
| 4 | `ccarp2612-og-6.3-004` | `plan/d6/ccarp2612-og-6.3-004.json` | single | `saas-tenant` | `handoff` | `knowledge` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d6/`
- `subdomain` は、すべて `6.3 Operational Handoff Completeness` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/6.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

  `check_ccar_f.py` の全体のエラーが、この指示書の問題と関係のない既存の1件（`ccarp2612-og-1.3-002` の references が計画と合わない。計画をやり直して、問題がまだ作り直されていないため）だけなら、止めずにコミットしてかまいません。作業メモにそう書いてください。

- このバッチで特に気をつけること：
  - **引き継ぎの資料（の中身）は、問題文に短い引用か項目の並びとして見せます。** 何が欠けているかを問題文で言いません（とくに 3 は `symptom`。原因を言わない）。答えは「書き足す資料（の項目）」で、新しい仕組みや監視を足すことではありません。
  - **数字・日付で決まる問題です。** 計画の `situation` の数字と日付（件数、1分あたりの上限、時間の枠、有効期限、退職の日、上限の金額、1日あたりの費用）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。計算の答え（「24日目に上限に達する」など）は問題文に書きません。
  - 3 は、Claude API のエラーを公式の形（HTTP ステータスとエラーの `type`）で見せます（作問ガイドの「4-1」と計画の `avoid`）。独自のログ行を作りません。エラーの意味（一時的か、自分の上限か）は問題文で言い換えません。
  - 4 は `knowledge` です。支出の上限に達したときの振る舞いを問題文で言いません（計画の `avoid`）。上限の金額は、チームが決めた数字として書きます。エラーの名前・コード・リセットの時刻で正誤が決まらないようにします（G-6.3-c）。
  - モデルの実際の名前・廃止の日付・状態の名前、キーの設定の画面や項目の名前で正誤が決まらないようにします。
  - 誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（収まらなければ作業メモに語数と理由を書く）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-6.3-001` | | |
| 2 | `ccarp2612-og-6.3-002` | | |
| 3 | `ccarp2612-og-6.3-003` | | |
| 4 | `ccarp2612-og-6.3-004` | | |
