# codex-089：CCAR-P 2612 の試作を直す（1回目：ccarp2612-og-3.8-004）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

試作8問（`codex-088`）のレビュー（`docs/ccar-p-2612/review/pilot.md`）で、7問が合格、1問が「直す」になりました。原因は計画の誤りで、計画はすでに直してあります。

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status --short
git branch --show-current                        # content/ccar-p-2612-author であること
git merge --no-edit app/ccar-p-2612-batches      # レビューの記録・直した計画・この指示書を取り込む
```

## 直す問題（1回目）

| 順 | 問題ID | レビューの記録 | 計画 |
|---|---|---|---|
| 1 | `ccarp2612-og-3.8-004` | `review/pilot.md` の「ccarp2612-og-3.8-004（ドロップダウン・YES/NO）」 | `plan/d3/ccarp2612-og-3.8-004.json`（`situation` と `avoid` を直した） |

- レビューの記録の「直すこと」だけを直します。合格した7問は変えません。
- 直したら、次を1行ずつ実行してからコミットします（例：「CCAR-P 2612 試作の直し：ccarp2612-og-3.8-004 の指示の長さを直す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-3.8-004` | | |
