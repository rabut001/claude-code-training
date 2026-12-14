# codex-091：CCAR-P 2612 の試作を直す（ユーザーの指摘2回目：ccarp2612-og-3.2-004 の答えの一覧と行）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

ユーザーが試作の作風を確認し、3.2-004 の行1（トークンの交換）がアプリと CRM の共同作業に読めると指摘しました。原因は計画の誤りで、答えの一覧にエージェントを加えて行を直すことにしました。計画と作問ガイドの「4-6」は直してあります（`docs/ccar-p-2612/review/pilot.md` の「ccarp2612-og-3.2-004（直す：…）」）。

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status --short
git branch --show-current                        # content/ccar-p-2612-author であること
git merge --no-edit app/ccar-p-2612-batches      # 直した計画・作問ガイド・レビューの記録・この指示書を取り込む
```

## 直す問題

| 順 | 問題ID | レビューの記録 | 計画 |
|---|---|---|---|
| 1 | `ccarp2612-og-3.2-004` | `review/pilot.md` の「ccarp2612-og-3.2-004（直す：行1が2つの部品の共同作業に読める。2026-12-14）」 | `plan/d3/ccarp2612-og-3.2-004.json`（`situation`・`tests`・`choices`・`rows`・`avoid` を直した） |

- 計画のとおりに作り直します。問題IDとファイルの場所は変えません。`answer` は新しい行に合わせ、`select` は 5 のままです。
- 作問ガイドの「4-6」の新しい決まり（主体の行は受け持つ側の動詞で1つの動作を書く、決め手の相手も答えの一覧に入れる）に従います。
- ほかの7問は変えません。
- 直したら、次を1行ずつ実行してからコミットします（例：「CCAR-P 2612 試作の直し：ccarp2612-og-3.2-004 の答えの一覧と行を直す」）。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 1 | `ccarp2612-og-3.2-004` | | |
