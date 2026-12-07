# codex-006：CCAR-F の問題を作る（通し運転の6問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-pilot`（作成済み。Claude Code のブランチ `app/ccar-f-plan` の `55dac7c` から作り、この指示書だけをコミットしてある）
- 作業フォルダ：`~/repos/claude-code-training.codex`（Codex 用の worktree）
- 前提：`AGENTS.md`（特に「3-1. 自作の問題（CCAR-F）」）、`docs/ccar-f/authoring-guide.md`（作問ガイド）、`docs/data-format.md` を読んでいること

## 背景

CCAR-F（Claude Certified Architect – Foundations）には、使える既存の問題集がありません。
そこで、**公式資料をもとに英語の問題を自作**します。分担は、計画（Claude）→ 作問（Codex）→ レビュー（Claude）です。
全体の流れと進み具合は `docs/tasks/claude-001-ccar-f-roadmap.md` にあります。

今回は本番の前の**通し運転**です。範囲を絞って6問だけ作り、作問ガイドと出題計画の弱いところを見つけます。
そのため、**作ってみて分かりにくかった点や、計画どおりに作れなかった点の報告**も、問題と同じくらい大事な成果です（「作業メモ」）。

- このブランチは `main` ではなく、Claude Code のブランチ `app/ccar-f-plan` から作っています。CCAR-F の試験ファイル・作問ガイド・計画・確認ツールが、まだ `main` にマージされていないためです。
- `app/ccar-f-*` のブランチを自分で取り込まないでください。計画などが更新されたときは、Claude Code かユーザーが取り込み方を伝えます。

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status                        # 変更が残っていないことを確認する
git switch content/ccar-f-pilot   # すでに切り替えてある場合はそのまま
git log --oneline -3              # 先頭がこの指示書のコミットであることを確認する
```

前の作業ブランチ `content/translate-ccar-p` は `main` にマージ済みです。そのままにしておいてかまいません。

## やること

出題計画 `docs/ccar-f/plan/s3.json` にある6問を、作問ガイドに従って作ります。

| 順 | 問題ID | TS | 種類 | 難しさ | 問い方（`ask`） |
|---|---|---|---|---|---|
| 1 | `ccarf-og-1.2-001` | 1.2 | 1つ選ぶ | 2 | `first-step` |
| 2 | `ccarf-og-1.2-002` | 1.2 | 1つ選ぶ | 2 | `most-effective` |
| 3 | `ccarf-og-1.2-003` | 1.2 | 1つ選ぶ | 2 | `most-effective` |
| 4 | `ccarf-og-1.3-001` | 1.3 | **2つ選ぶ** | 2 | `select-n` |
| 5 | `ccarf-og-1.3-002` | 1.3 | 1つ選ぶ | 2 | `most-effective` |
| 6 | `ccarf-og-1.3-003` | 1.3 | 1つ選ぶ | 3 | `most-effective` |

- 6問とも、シナリオは S3（Multi-Agent Research System）、分野は D1 です。
- 置き場所：`data/questions/ccar-f/d1/<問題ID>.json`
- 使う材料は、計画（`docs/ccar-f/plan/s3.json`）と、まとめ資料（`docs/ccar-f/notes/00-exam.md`、`docs/ccar-f/notes/d1.md` の 1.2・1.3）だけです。**資料を探したり読んだりする必要はありません**（作問ガイドの「1」）。
- `ja` は `{ "status": "todo" }` にします。和訳は別の作業です。
- 書き方の例として、`tests/fixtures/questions/ccar-f/d1/ccarf-og-1.3-900.json`（アプリ開発用のサンプル）があります。形だけの参考で、文章の質の手本ではありません（`explanation` が空、`references` がないなど、作問ガイドに合っていないところがあります）。

### 特に気をつけること

作問ガイドのとおりですが、通し運転で確かめたい点なので、改めて書きます。

- **計画の `situation` が問題文の材料**です。数値や観察できる事実を残し、言い回しは自由に整えてかまいません。答えを変えない細部は足してよいですが、答えを変える条件は足しません。
- **`tests`（確かめる原則）を問題文や選択肢に書かない**でください。答えを教えてしまいます。
- **選択肢の長さをそろえ、正解だけが長く詳しくならない**ようにします。
- **知識の誤り（`kind` が `knowledge`）の選択肢**は、計画に書かれた名前（`memory: 'project'`、`maxTurns`、CLAUDE.md など）をそのまま使います。新しい名前を作りません。
- **各問の `avoid` を守ります。** 特に次の2つです。
  - Task ツールは、最初に出てくるところで "the Task tool (named `Agent` in current versions of the Agent SDK)" と書きます（G-1.3-a）。
  - `allowedTools` は、どの選択肢にも出しません（G-1.3-b）。
- 複数選ぶ問題（`ccarf-og-1.3-001`）は、問いの中で "Which TWO ...?" と数を示します。
- 計画どおりでは正解が1つに決まらない、状況が不自然になる、などの問題に気づいたら、**計画を変えずに**作業メモに書いてください。そのまま作れる範囲で作り、作れない問題は作らずに止めてかまいません。

### 並行作業での注意

- 変更してよいのは、`data/questions/ccar-f/` と、この指示書の「状態」と「作業メモ」だけです。
- 計画（`docs/ccar-f/plan/`）、まとめ資料（`docs/ccar-f/notes/`）、作問ガイド、`tools/`、`tests/` は変更しません。直したほうがよい点は作業メモに書きます。
- `./dev serve` でアプリを確認する場合は、worktree の `.env` のとおり **8001番**（http://localhost:8001）を使います。問題はアプリの「CCAR-F」に英語で出ます。

## 確認

6問を作ったら、次の2つを実行します。

```bash
./dev check
./dev py tools/check_ccar_f.py
```

- `./dev check` は、エラー0件で通ることが必要です。CCAR-F の問題数が予定の180問に足りないという警告は、予想どおりなので無視してかまいません。
- `tools/check_ccar_f.py` は、計画との一致、選択肢ごとの `note` と `explanation`、参考資料、長さの目安などを確かめます。**エラーは0件**にします。警告が残る場合は、理由を作業メモに書きます。
  - この worktree には `.cache/ccar-f/sources/S01.txt`（試験ガイド）がないので、「公式サンプルとの言い回しの重なりは確かめていません」という警告が出ます。これは Claude がレビューで確かめるので、無視してかまいません。
- `docker` が使えない場合は、`python3 tools/validate.py`、`python3 tools/check_ccar_f.py`、`python3 -m unittest discover -s tests` で代わりにできます（`AGENTS.md` の「5」）。

**完了の条件**：6問すべてがあり、上の確認がエラー0件で通ること。作業メモが書かれていること。

## コミット

- 6問を**1つのコミット**にします（例：「CCAR-F の通し運転の6問を作る」）。コミットの前に、上の「確認」を通します。
- この指示書の「状態」と「作業メモ」の更新も、このブランチでコミットします。
- push と `main` へのマージはしません。終わったらユーザーに伝えてください。次は Claude がレビューします。

## このあと（レビュー）

- Claude がレビューし、1問ごとに「合格／直す／捨てる」を決めます。記録は Claude のブランチの `docs/ccar-f/review/` に書きます。
- 「直す」になった問題は、このブランチで直します（直し方は、レビューの記録に書きます）。2回直しても通らなければ捨てて、Claude が計画を作り直します。
- そのあと、ユーザーが作風を確認します。

## 作業メモ（Codex が書く）

### 問題ごと

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由など） |
|---|---|---|---|
| 1 | `ccarf-og-1.2-001` | 未着手 | |
| 2 | `ccarf-og-1.2-002` | 未着手 | |
| 3 | `ccarf-og-1.2-003` | 未着手 | |
| 4 | `ccarf-og-1.3-001` | 未着手 | |
| 5 | `ccarf-og-1.3-002` | 未着手 | |
| 6 | `ccarf-og-1.3-003` | 未着手 | |

### 通し運転のふりかえり

次の点を、箇条書きで書いてください。なければ「なし」と書きます。

- 作問ガイドで、分かりにくかった・足りなかったところ
- 計画で、そのままでは問題にしにくかったところ（項目の不足、`situation` の情報の過不足など）
- 計画とまとめ資料だけでは書けず、資料を見たくなったところ（どの事実か）
- `tools/check_ccar_f.py` の確認で、的外れだった・足りなかったところ
- そのほか、本番（180問）に向けて変えたほうがよいこと
