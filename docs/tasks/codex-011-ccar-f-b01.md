# codex-011：CCAR-F の問題を作る（b01：TS 1.2・1.3 の残り4問）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-f-author`（この指示書の「最初の1回だけ」で作る）
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」

## 背景

試作（通し運転と試作2）が終わり、残りの問題を TS ごとのバッチで作ります（`docs/ccar-f/batches.md`）。
これが最初のバッチで、量産の流れ（Claude が `./dev codex` で Codex を起動し、1問ずつコミットする）を確かめる試しも兼ねています。**流れの中で困ったこと**（手順の分かりにくさ、実行制限で失敗したコマンドなど）も、作業メモに書いてください。

これまでとの違い：

- ブランチは、バッチごとに作らず `content/ccar-f-author` を続けて使います。各バッチの最初に `app/ccar-f-batches` を取り込みます。
- **1問できるたびに、その1問だけをコミット**します。途中で止まっても、次の実行でコミット済みの問題を飛ばして続けられるようにするためです。

## 最初の1回だけ

試作の12問を集めた `content/ccar-f-author` を作ります。

```bash
cd ~/repos/claude-code-training.codex
git status                                   # 変更が残っていないこと
git switch -c content/ccar-f-author content/ccar-f-pilot2
git merge --no-edit content/ccar-f-pilot     # 通し運転の6問を足す（ぶつからないことを確認済み）
```

すでに `content/ccar-f-author` があり、そこにいるなら、この節は飛ばします。そのあと、手順の「3」（`git merge --no-edit app/ccar-f-batches`）から続けます。

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.2-006` | `plan/s3.json` | S3 | `symptom` | 3 | `most-effective` |
| 2 | `ccarf-og-1.2-007` | `plan/s3.json` | S3 | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarf-og-1.3-006` | `plan/s4.json` | S4 | `knowledge` | 2 | `best-approach` |
| 4 | `ccarf-og-1.3-007` | `plan/s4.json` | S4 | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d1/`。どれも1つ選ぶ問題です。
- 材料：計画と、まとめ資料（`notes/00-exam.md`、`notes/d1.md` の 1.2・1.3）。
- このバッチで特に気をつけること：
  - 3・4 は、初めての **S4**（Developer Productivity with Claude）の問題です。設定は `notes/00-exam.md` の「2」に足しました。Agent SDK で作った開発者向けのツールで、問題文では "your tool" "the tool" と書けます。
  - 1（`symptom`）は、コーディネーターのアウトラインやサブトピックの一覧を問題文に出しません。「アウトラインが狭い」とも書きません（計画の `situation` と `avoid`）。
  - 3（`knowledge`）は、問題文に fork・branch・copy という言葉を使いません。選択肢の名前（`fork_session=True`、`enable_file_checkpointing=True`、`rewind_files()`）は計画のとおりに書きます。
  - 4（`symptom`）は、`tools` と `disallowedTools` を選択肢の外に出しません。`allowedTools` はどこにも出しません（G-1.3-b）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarf-og-1.2-006` | 作成・検証済み、未コミット | 計画からの変更なし。現在の設計→40件中18件の専門家レビュー→ログと発見内容の順。アウトラインの中身と原因は問題文に出していない。問題文82語、選択肢23〜26語、理由と解説98語。 |
| 2 | `ccarf-og-1.2-007` | 作成・検証済み、未コミット | 計画からの変更なし。比較35%と広い調査20%の実測を条件に、固定上限・安いモデル・依頼別の人数調整を選び分ける。問題文77語、選択肢25〜27語、理由と解説91語。 |
| 3 | `ccarf-og-1.3-006` | 作成・検証済み、未コミット | 計画からの変更なし。問題文に fork・branch・copy を使わず、編集しない条件と分析セッションを残す条件を明記。Python の識別子は計画どおり。問題文79語、選択肢26〜29語、理由と解説95語。 |
| 4 | `ccarf-og-1.3-007` | 作成・検証済み、未コミット | 計画からの変更なし。`tools` と `disallowedTools` は選択肢だけで使った。問題文72語、選択肢21〜22語、理由と解説96語。`disallowedTools` に対する確認ツールの部分一致の警告を保留（下記）。 |

### 流れについて

- 実施日：2026-12-08。既存の試作12問に英語の4問を追加し、CCAR-F は16問。4問とも `ja.status` は `todo`。参考資料、型に応じた書き方、メタデータは計画どおり。正解は4問とも最長の選択肢ではなく、最長／最短の比は1.05〜1.13。
- 検証：1問ずつ `python3 tools/validate.py && python3 tools/check_ccar_f.py` を実行し、いずれもエラー0。全問作成後の `python3 -m unittest discover -s tests && python3 tools/validate.py && python3 tools/build.py` は成功（101テスト合格）。最後の `python3 tools/check_ccar_f.py` もエラー0。
- 残った警告：
  - `validate.py` の予定180問に対して16問という警告1件は、量産途中のため。
  - `check_ccar_f.py` の警告は2件。`.cache/ccar-f/sources/S01.txt` がないため、公式サンプルとの類似表現の機械的確認は未実施。計画とまとめ資料のサンプル回避条件には従ったが、キャッシュを用意して再確認が必要。
  - もう1件は `ccarf-og-1.3-007` の選択肢dに対するもの。計画が指定する `disallowedTools` に `allowedTools` が部分文字列として含まれるため、`tools/check_ccar_f.py` の `if "allowedTools" in text` が検出する。後者を独立した識別子として使用していない。計画の名前を守り、担当外の確認ツールは直していない。Claude には識別子単位の判定への修正を依頼する。
- 困ったこと・分かりにくかったこと：
  - `git status` は開始時にクリーンで、開始ブランチは `content/ccar-f-pilot2`（`37d7d77`）。`git merge main` は共有 `.git/worktrees/claude-code-training.codex/ORIG_HEAD.lock` に対する `Read-only file system` で失敗した。`git switch -c content/ccar-f-author content/ccar-f-pilot2` と `git checkout content/ccar-f-author` は同じ場所の `index.lock` に対する読み取り専用エラーで失敗した。権限の追加承認はこの実行環境では要求できない。
  - 指示どおり質問せず作問を進めるため、`git diff --binary HEAD...content/ccar-f-pilot` と `git diff --binary HEAD...app/ccar-f-batches` の差分を、この順に `git apply --check` 後 `git apply` した。前者の参照は `3517bdd`、後者は `2f8c4f5`。これは作業フォルダへの内容の反映だけで、履歴のマージではない。試作2の6問は維持し、通し運転の6問を加えた。指示書・計画を反映してから作問した。担当外のファイルに見える差分はこれらのブランチ由来で、独自に編集していない。
  - Git 操作を再確認したところ、`git branch content/ccar-f-author content/ccar-f-pilot2` は成功し、同名の参照は作成された。ただし切り替えは失敗したままで、**現在のブランチは `content/ccar-f-pilot2`、`content/ccar-f-author` もまだ `37d7d77` を指す**。ブランチが存在するだけで初回の準備が完了したと判断しないこと。
  - `git add -- data/questions/ccar-f/d1/ccarf-og-1.2-006.json` は成功したが、その後の `git restore --staged` と `git reset -- <同ファイル>` は `index.lock` の読み取り専用エラーで失敗。**この1問だけステージ済み、ほかは未ステージ／未追跡**。指定ブランチへ切り替えられないため、現在の別作業ブランチにはコミットしていない。1問ごとのコミットと完了メモのコミットは未実施なので、冒頭の状態は `作業中` のままにした。
  - `./dev validate` と `./dev check` は Docker ソケットへの接続が `permission denied` で失敗。AGENTS.md の例外に従い、Linux 側の標準ライブラリだけの Python コマンドを使った。追加パッケージは導入していない。
  - 取り込み元からの空行により、`git diff --check` は `docs/ccar-f/review/pilot2.md:232` の末尾空行を指摘する。作問ファイルの警告ではなく、担当外のため修正していない。
- 引き継ぎ：`.cache/ccar-f/handoff/codex-011-b01/` に、今回の4問それぞれの追加パッチ、指示書の状態・作業メモだけのパッチ、2つの取り込み元の差分、質問JSONと指示書のバックアップを保存した。**未コミットの問題を破棄する再開手順を実行する前に、このバックアップを確保すること。** 共有 `.git` の切り替え・マージができる環境で、バックアップと取り込み相当の作業差分を照合したうえで初回のブランチ準備と正式なマージを行い、今回の4問は1問ずつ復元・確認・コミットする。全体確認後に状態を `完了` にしてメモをコミットする。現状では `ccarf-status` が使うブランチの archive に新しい問題は入らないので、今回の問題は作業フォルダまたはバックアップからレビューすること。push はしていない。
- git に書き込めなかったため、4問は codex-012 でコミットした
