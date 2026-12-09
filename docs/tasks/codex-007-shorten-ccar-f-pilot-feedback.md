# codex-007：CCAR-F の通し運転の6問の理由と解説を短くする

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-f-pilot`（codex-006 と同じ。続けて使う）
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 前提：codex-006 を終えていること。`docs/ccar-f/authoring-guide.md`（作問ガイド）の「4-4」を読んでいること

## 背景

codex-006 で作った6問は、Claude のレビューで6問とも合格しました（`docs/ccar-f/review/pilot.md`）。
そのあとユーザーが作風を確認したところ、**選択肢ごとの理由（`note`）と解説（`explanation`）が長すぎる**という指摘がありました。

| | 1問の理由と解説の合計（英語の語数、中央値） |
|---|---|
| CCDV-F | 60 |
| CCAR-P | 96 |
| 試験ガイドの公式サンプル | 約75 |
| **codex-006 の6問** | **150** |

学習者はスマホで答え合わせを読むので、これを短くします。ユーザーの承認を得て、作問ガイドの「4-4」を次の目安に改めました。

| 項目 | 目安 | 書き方 |
|---|---|---|
| 正解の `note` | 1文、約20語（25語まで） | 原則を書く |
| 誤りの `note` | 1文、約15語（20語まで） | なぜこの問題の答えではないかだけを書く。「何なら解決するか」は、書かないと誤解されるときだけ |
| `explanation` | 1文、15〜25語（30語まで） | 正解の原則だけ。誤りの選択肢を1つずつまとめ直さない |
| 1問の合計 | 4択で80〜100語（110語まで）。選択肢が5つの問題は約15語多くてよい | |

`tools/check_ccar_f.py` も、この上限を超えると警告を出すようにしました。

## 始めかた

改めた作問ガイドと確認ツールは、Claude Code のブランチ `app/ccar-f-review` にあります。これを取り込んでから始めます。

```bash
cd ~/repos/claude-code-training.codex
git status                        # 変更が残っていないことを確認する
git branch --show-current         # content/ccar-f-pilot であることを確認する
git merge app/ccar-f-review       # 作問ガイド・確認ツール・レビューの記録・この指示書を取り込む
```

- 取り込むのは、この指示書で指定した `app/ccar-f-review` だけです。ほかの `app/ccar-f-*` は取り込みません。
- 取り込んだあと、`./dev py tools/check_ccar_f.py` を実行すると、6問の長さの警告が出ます（いまの長さのため）。これを0件にするのが今回の作業です。

## やること

`data/questions/ccar-f/d1/` の6問について、**`en.options[].note` と `en.explanation` だけ**を書き直します。

- 問題文、選択肢の文、正解、そのほかのフィールドは**変えません**。レビューで合格した部分なので、変えると解き直しが必要になります。
- 理由の**中身は変えず、短く**します。レビューで確かめた理由（`docs/ccar-f/review/pilot.md`）から外れないようにします。
  - 1.3-002 の「1つにまとめる」選択肢の理由は、codex-006 で直したとおり「コーディネーターが検索と文書の分析を順番に扱うことは変わらない」の趣旨を残します。
  - 1.3-003 の CLAUDE.md の選択肢の理由は、「届かない」ではなく「依頼ごとに変わる条件を書く場所ではない（範囲が違う）」の趣旨を残します。
- 理由は、問題文の条件か資料の事実に結びつけます（例：「繰り返しはまれなので」）。
- 選択肢を記号（A、B…）で指しません。

### 例（ccarf-og-1.2-001）

ユーザーとの相談で使った例です（合計約75語）。そのまま使ってもかまいませんし、より良い言い回しにしてもかまいません。

| 選択肢 | `note` |
|---|---|
| a（キャッシュ） | Repeats are rare, so a report cache would almost never be hit. |
| b（正解） | The coordinator should match delegation to each request, skipping stages a simple question does not need. |
| c（すべて並列） | Every stage would still run for simple questions, and the later stages need earlier results anyway. |
| d（分類器） | A second system adds routing and upkeep when the existing coordinator can already choose the subagents. |

`explanation`：Scale delegation to each request instead of sending every query through the full pipeline.

## 確認

```bash
./dev check
./dev py tools/check_ccar_f.py
```

- どちらもエラー0件にします。
- `check_ccar_f.py` の長さの警告（`note`、`explanation`、合計）は**0件**にします。ほかの警告が残る場合は、理由を作業メモに書きます（S01 がないための警告は、codex-006 と同じく無視してかまいません）。
- 変えたのが `note` と `explanation` だけであることを、`git diff` で確かめます。

**完了の条件**：6問の長さの警告が0件で、上の確認がエラー0件で通ること。作業メモが書かれていること。

## コミット

- `app/ccar-f-review` の取り込み（マージのコミット）と、6問の書き直し（1つのコミット。例：「CCAR-F の通し運転の6問の理由と解説を短くする」）に分けます。
- この指示書の「状態」と「作業メモ」の更新も、このブランチでコミットします。
- push と `main` へのマージはしません。終わったらユーザーに伝えてください。Claude が、変えた理由と解説だけをもう一度レビューします。

## 作業メモ（Codex が書く）

| 問題ID | 合計語数（前 → 後） | メモ |
|---|---|---|
| `ccarf-og-1.2-001` | 152 → 87 | キャッシュの低い利用率、工程間の依存関係、分類器の追加負担という理由を維持。 |
| `ccarf-og-1.2-002` | 149 → 91 | 割り当て段階での重複防止、並列性の維持、URL が違っても探索範囲が重なる点を維持。 |
| `ccarf-og-1.2-003` | 151 → 89 | コーディネーターによる反復と、直接連絡・開示・初期容量の追加では解決しない理由を維持。 |
| `ccarf-og-1.3-001` | 184 → 111 | 完全な調査結果と出典情報の明示的な受け渡しを維持。5択のため合計は4択より多いが、125語の上限以内。 |
| `ccarf-og-1.3-002` | 142 → 88 | 検索を1つにまとめても、コーディネーターによる検索と文書分析の直列実行は変わらないと説明。 |
| `ccarf-og-1.3-003` | 170 → 95 | `CLAUDE.md` は共有する永続的な指示の場所であり、依頼ごとに変わる制約とは範囲が違うと説明。 |

- 短くするときに迷ったところ、目安が合わないと感じたところ：目安が合わない点はなし。`1.3-002` の単一検索エージェント内での並列実行を否定しないこと、`1.3-003` の `CLAUDE.md` を「届かない」と説明しないことに注意し、レビュー済みの趣旨を残した。
- 作業日：2026-12-08。指定の `app/ccar-f-review` を先に取り込み、マージコミットは `f048c66`。ほかの `app/ccar-f-*` は取り込んでいない。
- 6問の25個の `note` と6個の `explanation` を、すべて1文に短縮。正解の `note` は16〜20語、誤りの `note` は15〜19語、`explanation` は20〜21語。語数は `tools/check_ccar_f.py` と同じ数え方。
- `./dev check`：成功。テスト86件、データ検証、ビルドが成功。残る警告1件は、CCAR-F が予定180問に対して6問であるため。
- `./dev py tools/check_ccar_f.py`：エラー0件、長さの警告0件。残る警告1件は `.cache/ccar-f/sources/S01.txt` がないため、公式サンプルとの言い回しの重なりを確認していないことによるもの。
- `git diff --unified=0 -- data/questions/ccar-f` で、問題データの変更は `en.options[].note` と `en.explanation` の31か所だけと確認。問題文・選択肢の文・正解・そのほかのフィールドは変更していない。`git diff --check` も成功。
- 次は Claude に、変更した理由と解説だけの再レビューを依頼する。push と `main` へのマージは行わない。
