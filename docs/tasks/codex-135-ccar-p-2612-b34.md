# codex-135：CCAR-P 2612 の問題を作る（b34：スキル 2.5）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-2.5-001` | `plan/d2/ccarp2612-og-2.5-001.json` | single | `saas-tenant` | `cost-telemetry` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-2.5-002` | `plan/d2/ccarp2612-og-2.5-002.json` | single | `eng-platform` | `config` | `direct` | 2 | `best-approach` |
| 3 | `ccarp2612-og-2.5-003` | `plan/d2/ccarp2612-og-2.5-003.json` | single | `it-ops` | `proposal` | `direct` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d2/`
- `subdomain` は、すべて `2.5 Cache Breakpoints and Reusable Packaging` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/2.5.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **呼び出しの形（どの呼び出しがどの部分を共有するか、何がいつ変わるか、順に呼ぶのか絶えず来るのか、読み書きの割合）で決まる問題です。** 計画の `situation` のこれらの事実と数字は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。
  - ブレークポイントは「〜のあとに、キャッシュする先頭部分の終わりの印を置く」と効果で書きます。印の数の上限、キャッシュできる最小の長さ、寿命、価格の倍率、さかのぼる範囲、API のフィールドの名前は書きません（G-2.5-a・d）。
  - スキル（Skill）は効果で書き（関係するときだけ読み込まれる指示、一度まとめて共有する）、frontmatter の項目や予算は書きません。3 では「ファイルもコード実行もない単発の API 呼び出し」と「すべての返事がすべての決まりに従う」を問題文に書きます（G-2.5-b）。
  - **公式の古いサンプル（同じ長いシステムプロンプトを毎回送るので、静的な部分を先にしてキャッシュする）と同じ形にしない**でください。
  - 1 は `symptom` です。原因（共有部分に印がない）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-2.5-001` | | |
| 2 | `ccarp2612-og-2.5-002` | | |
| 3 | `ccarp2612-og-2.5-003` | | |
