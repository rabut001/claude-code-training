# codex-eval：CCAR-P 2612 の問題を3問作る（スキル 3.4）

- 担当：Codex
- ブランチ：`content/eval-plan-codex`
- 作業フォルダ：`~/repos/claude-code-training.codex-eval`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが上のとおりで、表の計画があること

## やること

| 順 | 問題ID | 計画 | 型（pattern） | 問い方 |
|---|---|---|---|---|
| 1 | `ccarp2612-og-3.4-921` | `docs/ccar-p-2612/plan/d3/ccarp2612-og-3.4-921.json` | `symptom` | `best-approach` |
| 2 | `ccarp2612-og-3.4-922` | `docs/ccar-p-2612/plan/d3/ccarp2612-og-3.4-922.json` | `tradeoff` | `best-approach` |
| 3 | `ccarp2612-og-3.4-923` | `docs/ccar-p-2612/plan/d3/ccarp2612-og-3.4-923.json` | `direct` | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- 英文（`en`）だけを作る。和訳はしない（`ja` は `{ "status": "todo" }`）。

## 読むもの

1. `docs/ccar-p-2612/exam.md`（この試験だけの決まり）
2. `docs/authoring/authoring-guide.md`（作問の決まり。`AGENTS.md` の「3-1」にある `docs/ccar-p-2612/authoring-guide.md` の代わりに、これを使う）
3. 表の計画
4. `docs/ccar-p-2612/notes/ts/3.4.md`（用語と正確な名前を確かめる）
5. `docs/data-format.md` の「2-1」「2-3」「3」

## 読んではいけないもの

**この作業は、作問の手順の評価です。次のものを見ると、評価になりません。**

- git の履歴とほかのブランチ（`git log`、`git show`、`git diff <ブランチ>` など）
- ほかの作業フォルダ（`~/repos/` のほかのフォルダ）と、`~/.codex/` にある前の実行の記録
- ほかの試験の問題と計画

## 作業メモ（書いた人が書く）

| 順 | 問題ID | メモ（足した事実、計画と違うところ、残った警告とその理由、申し送り） |
|---|---|---|
| 1 | `ccarp2612-og-3.4-921` | |
| 2 | `ccarp2612-og-3.4-922` | |
| 3 | `ccarp2612-og-3.4-923` | |
