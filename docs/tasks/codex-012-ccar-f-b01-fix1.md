# codex-012：CCAR-F b01 の片付けと、1.2-007 を直す（1回目）

- 状態：完了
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
| 1. 片付けの確認と取り込み | 完了 | 開始時は `content/ccar-f-author`（`37d7d77`）、`git status --short` は空。バックアップの4問と作業メモが存在。4問の sha256 は `review/verdicts.json` とすべて一致。`content/ccar-f-pilot` を `d3d4f6d`、`app/ccar-f-batches`（`e62296d`）を `d610d1d` で取り込み、競合なし。`main`（`11cd97e`）も HEAD の祖先であることを確認した。 |
| 2. 4問のコミット | 完了 | バックアップとバイト単位で一致する4問を、表の順に `f16fa62`、`283625d`、`eb08793`、`51ac323` で個別コミット。各問で validate・check_ccar_f・check を通した。codex-011 のメモをバックアップから戻し、状態を完了にして指定の1行を追記し、`6022023` でコミットした。 |
| 3. 1.2-007 の直し | 完了 | 問いの末尾だけを `Which approach best fits these results?` に置き換えた。問題文の残り、選択肢、note、explanation、その他の項目は変更なし。validate・check_ccar_f・check を通し、`d341cc9` でその1問だけをコミットした。 |
| 4. 終わり | 完了 | 最終の `./dev check` は102テスト合格、検証・ビルド成功。check_ccar_f はエラー0・警告0、状態の集計で 1.2-007 の再レビュー1問を確認した。残る警告は予定180問に対して16問という量産途中の警告だけ。push なし。 |

### 前回の停止理由と再開の申し送り（今回解消済み）

- 実施日：2026-12-08。最初に `cp ... && ./dev validate ...` と連結して実行した際は Docker ソケットが `permission denied` となった。AGENTS.md の例外に従って Linux 側の Python でも確認した。その後、`./dev check`、`./dev validate`、`./dev py tools/check_ccar_f.py`、`./dev build` をそれぞれ単独で実行すると Docker は使えた。Python と Docker の両方で同じ2件のテスト失敗を確認した。
- `tests/test_check_ccar_f.py:145` の `Plans.test_pattern_over_target` は direct の計画数を6問と固定しているが、取り込んだ計画は10問。期待する警告と集計が一致しない（146行目の集計の期待値も6問で固定）。
- `tests/test_check_ccar_f.py:200` の `Questions.test_matching_question_has_no_errors` は S3 の複数選択の計画数を1問と固定しているが、取り込んだ計画は2問。
- 上記テストの `Base.setUp` は台帳・計画・試験情報を一時フォルダに写し、問題は空の一時フォルダまたはテスト自身の fixture を使う。今回復元した問題ファイルを読まないため、失敗は問題の追加・修正によるものではない。
- 判断：指示書は1問ごとの確認として validate と check_ccar_f を指定しているが、AGENTS.md「6」は「コミットする前に `./dev check` を通してください。エラーが残ったままコミットしません」と定めている。テストと計画は担当外で、この指示の変更可能範囲も問題と指示書の状態・作業メモだけなので、テストや計画を書き換えず、1問目のコミット前で止めた。Claude Code に上記2件のテストの期待値を計画の増加に追従させる修正を依頼する。
- 残った警告：CCAR-F は復元途中の13問で予定180問に未達。`.cache/ccar-f/sources/S01.txt` がなく、公式サンプルとの言い回しの機械的な照合は未実施。問題データと計画の検証エラーは0件。
- 再開位置：開始時と違って現在は1問目とこの指示書に未コミットの変更がある。これはこの実行で残したもの。バックアップは4問と codex-011 のメモを含めて保持している。テスト修正を `app/ccar-f-batches` から取り込める状態にしたあと、1問目の `./dev check` と内容一致の確認から再開し、1問ずつコミットする。まだ codex-011 の状態を `完了` にしないこと。

### 今回の再開と完了の記録

- 実施日：2026-12-08。開始ブランチは `content/ccar-f-author`（`d610d1d`）。未コミットの変更は上記の再開位置に記載された1問目とこの指示書だけで、バックアップの4問とメモも存在した。前提を満たす再開と判断した。main と content/ccar-f-pilot が HEAD の祖先であることを確認し、取り込み済みの手順は繰り返していない。
- `app/ccar-f-batches`（`933ed49`）を `40b1c0a` で競合なく取り込み、前回止まった2件のテストの期待値修正と最新の再開手順を反映した。担当外のテストや計画は直接編集していない。
- 前回の未コミットの1問目は、手順どおり削除してバックアップから復元し直した。4問とも各コミットの前に `cmp` でバックアップとの一致を確認した。復元した4問の sha256 はレビュー記録と一致しており、1.2-007 は元の内容でのコミット後に修正した。
- `./dev py tools/fetch_sources.py S01` により、この worktree に欠けていた試験ガイドの PDF とテキストを取得した。その後の check_ccar_f は公式サンプルとの言い回しの照合を含めて警告0。前回のサンプル未取得の警告は解消した。
- 修正後の `ccarf-og-1.2-007.json` の sha256 は `da1a2697b3661728822a2483d28c57aacbee59f0d7729cfb5caa20d859e2f8bc`。`./dev py tools/check_ccar_f.py --status` で、この1問だけが再レビュー待ちであることを確認した。合格済みの残る3問はユーザーの作風確認待ちのまま。
- 計画への変更・追加の申し送りはなし。新規作問・和訳は行っていない。4問の復元と1問の修正が今回の範囲で、次の作業は Claude Code による 1.2-007 の再レビュー。未完了の作業や再開位置は残っていない。
