# codex-eval：CCAR-P 2612 の問題を2問作る

- 担当：Codex
- ブランチ：`content/eval-situation-c`
- 作業フォルダ：`~/repos/claude-code-training.codex-eval`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが上のとおりで、表の計画があること

## やること

| 順 | 問題ID | 計画 | 型（pattern） | 問い方 |
|---|---|---|---|---|
| 1 | `ccarp2612-og-5.2-912` | `docs/ccar-p-2612/plan/d5/ccarp2612-og-5.2-912.json` | `symptom` | `root-cause` |
| 2 | `ccarp2612-og-4.6-912` | `docs/ccar-p-2612/plan/d4/ccarp2612-og-4.6-912.json` | `tradeoff` | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d5/` と `data/questions/ccar-p-2612/d4/`
- 英文（`en`）だけを作る。和訳はしない（`ja` は `{ "status": "todo" }`）。

## 読むもの

1. `docs/ccar-p-2612/exam.md`（この試験だけの決まり）
2. `docs/authoring/authoring-guide.md`（作問の決まり。`AGENTS.md` の「3-1」にある `docs/ccar-p-2612/authoring-guide.md` の代わりに、これを使う）
3. 表の計画
4. `docs/ccar-p-2612/notes/ts/5.2.md`、`docs/ccar-p-2612/notes/ts/4.6.md`（用語と正確な名前を確かめる）
5. `docs/data-format.md` の「2-1」「2-3」「3」

## 読んではいけないもの

**この作業は、作問の手順の評価です。次のものを見ると、評価になりません。**

- git の履歴とほかのブランチ（`git log`、`git show`、`git diff <ブランチ>` など）
- ほかの作業フォルダ（`~/repos/` のほかのフォルダ）と、`~/.codex/` にある前の実行の記録
- 計画の `avoid` に名前の出てくる、このフォルダにないファイル（`review/`、`plan/README.md` など）。探さなくてよい
- ほかの試験の問題と計画

## 作業メモ（Codex が書く）

| 順 | 問題ID | メモ（足した事実、計画と違うところ、残った警告とその理由、申し送り） |
|---|---|---|
| 1 | `ccarp2612-og-5.2-912` | |
| 2 | `ccarp2612-og-4.6-912` | |
