# codex-202：CCAR-P 2612 の問題を作る（b72：スキル 5.3）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d5`
- 作業フォルダ：`~/repos/claude-code-training.codex-d5`
- 取り込むブランチ：`app/ccar-p-2612-d5`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d5` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d5` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-5.3-001` | `plan/d5/ccarp2612-og-5.3-001.json` | single | `it-ops` | `handoff` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccarp2612-og-5.3-002` | `plan/d5/ccarp2612-og-5.3-002.json` | single | `saas-tenant` | `cost-telemetry` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-5.3-003` | `plan/d5/ccarp2612-og-5.3-003.json` | single | `eng-platform` | `adr` | `direct` | 2 | `evaluate-proposal` |
| 4 | `ccarp2612-og-5.3-004` | `plan/d5/ccarp2612-og-5.3-004.json` | single | `healthcare` | `architecture` | `knowledge` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d5/`
- `subdomain` は、すべて `5.3 Risk Assessment and Ranking` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/5.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **順位づけの問題です。** 問題文には、それぞれのリスクの届く範囲・頻度・持っているもの・失敗が広がる範囲・すでにある守りを、計画の `situation` のとおりにすべて書きます。抽象的にはいちばん怖く聞こえるリスク（インジェクション、サプライチェーンなど）を、問題文の数字や事実で順位を下げる形です。計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。
  - 1・2 は数字が決め手です（1 は 500回中6回 × 1日900件、2 は 1.2M＋1.3M＝2.5M トークン／分 と上限 2.0M）。数字は計画どおりに入れ、計算の答え（1日約11件、125%）は問題文に書きません。
  - 4 は `knowledge` です。仕組みの振る舞い（遠隔のサーバーは承認のあとに変わりうる、固定した手元の版は変わらない）で決まります。製品や機能の名前、設定の名前で正誤が決まらないようにします（G-5.3-d）。
  - 前のバッチ（b70・b71）では、選択肢だけの解答役が全問を当てました。正解の選択肢を原則の言葉で書かず、誤りの選択肢の「受け入れること」に欠点をにおわせる言葉を入れないでください。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（事実が多いときは、退けるのに使わない背景を削る）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-5.3-001` | 完了 | 計画どおり作問。6/500×900≒10.8件/日の計算は理由にのみ記載。3つの確認は成功し、この問題の警告はなし。 |
| 2 | `ccarp2612-og-5.3-002` | 完了 | 計画どおり作問。無キャッシュ・組織上限・workspace の共有・時間帯を明記し、125%は理由にのみ記載。3つの確認は成功し、この問題の警告はなし。 |
| 3 | `ccarp2612-og-5.3-003` | | |
| 4 | `ccarp2612-og-5.3-004` | | |
