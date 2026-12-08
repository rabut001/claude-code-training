# codex-012：CCAR-F b01 の片付けと、1.2-007 を直す（1回目）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」。ただし、手順の 1〜3 の代わりに、この指示書の「1. 片付けの確認と取り込み」を行う
- 前提：ユーザーが「1」の片付けを済ませていること。済んでいなければ、何も変えずに止めて、作業メモにそう書く

## 背景

codex-011 では、実行制限で git に書き込めませんでした。Codex は、取り込み元の差分を作業フォルダに当てて4問を作り、`.cache/ccar-f/handoff/codex-011-b01/` にバックアップを残しました（ありがとうございました。おかげで4問はそのままレビューできました）。
今回は git に書き込める状態で動かすので、作業フォルダを正しい状態に戻し、4問を1問ずつコミットします。そのあと、レビュー（`docs/ccar-f/review/b01.md`）で「直す」になった 1.2-007 を直します。

## 1. 片付けの確認と取り込み

`git reset`・`git clean`・`git switch` は Codex の実行ルールで許可されていないので、作業フォルダの片付けは**ユーザーが先に行います**（1回だけ）。

```bash
# ユーザーが行う（Codex の worktree で）
cd ~/repos/claude-code-training.codex
ls .cache/ccar-f/handoff/codex-011-b01/     # 4問の .json と codex-011-ccar-f-b01.md があること
git reset --hard                            # codex-011 で当てた差分とステージを捨てる（.cache/ は消えない）
git clean -fd                               # 当てた差分で増えた未追跡のファイルを消す（.gitignore のものは消えない）
git switch content/ccar-f-author            # codex-011 で作った参照（37d7d77）
```

Codex は、次を確かめてから取り込みます。

```bash
git branch --show-current                   # content/ccar-f-author であること
git status --short                          # 何も出ないこと
ls .cache/ccar-f/handoff/codex-011-b01/     # バックアップがあること
git merge --no-edit content/ccar-f-pilot    # 通し運転の6問
git merge --no-edit app/ccar-f-batches      # 計画・指示書・レビューの記録
```

- 確認のどれかが違ったら、何も変えずに止めて、作業メモに書く。
- 取り込みでぶつかったら、`git merge --abort` して止め、作業メモに書く（ぶつからないことは確認済み）。

## 2. codex-011 の4問をコミットする

バックアップの4問を、1問ずつ戻してコミットします。**中身は変えません**（レビューは、このファイルの sha256 で記録してあります）。

| 順 | 問題ID | 戻す先 |
|---|---|---|
| 1 | `ccarf-og-1.2-006` | `data/questions/ccar-f/d1/` |
| 2 | `ccarf-og-1.2-007` | `data/questions/ccar-f/d1/` |
| 3 | `ccarf-og-1.3-006` | `data/questions/ccar-f/d1/` |
| 4 | `ccarf-og-1.3-007` | `data/questions/ccar-f/d1/` |

- 1問ごとに `cp` → `./dev validate && ./dev py tools/check_ccar_f.py` → その1問だけをコミット（例：「CCAR-F b01：ccarf-og-1.2-006 を作る（codex-011）」）。
- 4問のあと、`docs/tasks/codex-011-ccar-f-b01.md` を、バックアップの同名ファイル（作業メモ入り）で置き換え、「状態」を `完了` にして、作業メモの末尾に「git に書き込めなかったため、4問は codex-012 でコミットした」と1行足してコミットする。

## 3. 1.2-007 を直す

`docs/ccar-f/review/b01.md` の「ccarf-og-1.2-007」の「直すこと」のとおりです。

- 問いの文だけを、決め手の条件（広い調査の網羅性を保つこと）を含まない形に変える。例："Which approach best fits these results?"
- 問題文のほかの部分、選択肢、`note`、`explanation` は変えない。
- 確認を通し、その1問だけをコミットする（例：「CCAR-F b01：ccarf-og-1.2-007 を直す（レビュー1回目）」）。

## 4. 終わり

`./dev check` を通し、この指示書の作業メモと「状態」（`完了`）を書いてコミットする。push はしない。

## 作業メモ（Codex が書く）

| 手順 | 状態 | メモ |
|---|---|---|
| 1. 片付けの確認と取り込み | | |
| 2. 4問のコミット | | |
| 3. 1.2-007 の直し | | |
| 4. 終わり | | |
