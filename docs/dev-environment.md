# 開発環境の設定（worktree、Docker、Codex）

環境を作るとき・消すときに読みます。ふだん守ること（自分の worktree の中だけで作業する、など）は `AGENTS.md` の「2」、コマンドは「5」にあります。

## 1. worktree の作り方と消し方

worktree は、統合用のフォルダで次のように作ります。

```bash
git worktree add ../claude-code-training.claude -b app/<内容> main
git worktree add ../claude-code-training.codex -b content/<内容> main
```

- 不要になった worktree は `git worktree remove <フォルダ>` で削除します（フォルダを直接消さない）。

## 2. Docker を worktree ごとに分ける

`./dev serve` を複数の worktree で同時に動かすと、コンテナの名前とポートがぶつかります。
そこで、各 worktree の直下に `.env`（git の管理対象外）を置いて分けます。コンテナのイメージは共通なので、作り直す必要はありません。
ネットワークも、Docker に最初からある共用のもの（`compose.yaml` の `network_mode: bridge`）を使うので、worktree ごとには作られません。

| worktree | `.env` の中身 |
|---|---|
| `.claude` | `COMPOSE_PROJECT_NAME=claude-cert-quiz-claude` と `WEB_PORT=8000` |
| `.codex` | `COMPOSE_PROJECT_NAME=claude-cert-quiz-codex` と `WEB_PORT=8001` |
| 分野ごとの worktree | `COMPOSE_PROJECT_NAME=claude-cert-quiz-<フォルダ名の末尾>` と、ほかと重ならない `WEB_PORT` |
| 統合用 | 置かない（既定の `claude-cert-quiz`、8000番。`.claude` と同時に serve しない） |

## 3. Codex の設定（実行制限）

worktree でコミットすると、git は統合用フォルダの `.git`（`~/repos/claude-code-training/.git`）に書き込みます。
Codex の実行制限で書き込める場所が起動フォルダの中だけになっていると、コミットが失敗します。
その場合は、Codex の設定で書き込み可能な場所に `~/repos/claude-code-training/.git` を追加してください。
