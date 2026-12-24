# 段階5-1：CCDV-P を始める前のツール（記録）

- 状態：完了（2026-12-24、Claude Code）
- ブランチ：`app/authoring-tools`（`~/repos/claude-code-training.claude-tools`）。`app/authoring-docs` の `2c3f6d4e` から切った。push とマージはしていない
- コミット：`3c138316`（試験の数の決め打ち）、`8386ded8`（そのほか全部）
- 元の決定：`approval-3-2.md` の「4」「6」、`roadmap.md` の「段階5」。`roadmap.md` の表は、段階4-1とぶつからないように直していない

## 1. 変えたこと

| # | 変えたこと | 場所 |
|---|---|---|
| 1 | 試験の設定を `docs/<試験ID>/exam.json` から読む。略号は `data/exams/<試験ID>.json` の `id_prefix`。間違いは、まとめて全部知らせる | `tools/exam_config.py`（新しい。`check_ccar_f.py` と `fetch_sources.py` が使う）、過去の3試験の `exam.json` |
| 2 | `exam.json` のない試験の名前はエラー | 同上、`dev` |
| 3 | `./dev author-status` のブランチは `questions_ref` から取る。`AUTHOR_REF`（`ccarf-status` は `CCARF_REF`）の指定が優先 | `dev` |
| 4 | `./dev codex` の試験は、指示書のファイル名に入っている試験IDで決める。決まらなければエラー。ID のすぐ後ろに版の番号（4桁）が続くときも、別の版とみてエラー（`ccar-f-2705` の指示書を `ccar-f` として動かさない） | `dev` |
| 5 | `plan_format` が `2` の計画の欄（`keep`・`withhold`・`question`・`show`・`gaps`・`avoid`）を確かめる。`gaps` の ID は、形と、スキルの番号が `targets.json` にあることを見る | `tools/check_ccar_f.py` |
| 6 | 手口4つを共通にした。使わない手口（`banned_traps`）、初めて出す名前（`first_mentions`）、出さない語（`banned_terms`）は設定から渡す | 同上 |
| 7 | 問題文の語数の警告を、目安を外れたときと、上限（`stem_max`・`dropdown_stem_max`）を超えたときで分けた。上限のない過去の試験の文は同じ | 同上 |
| 8 | 作成コマンド `./dev new-exam <試験ID> --flow full\|partial` | `tools/new_exam.py`、`dev` |
| 9 | e2e とビルドのテストは、試験の数を `data/exams/` から数え、タイルを試験IDで選ぶ | `tests/e2e/e2e_app.py`、`tests/test_validate.py` |

足したテスト：`tests/test_exam_config.py`、`tests/test_new_exam.py`、`tests/test_dev.py`（170件 → 208件）。
うち1件は、リポジトリのひな形で両方の流れが作れるかを見る。`docs/authoring/templates/data-exam.json` ができるまでは飛ばす。

## 2. 決めたこと

### 2-1. 作った直後の `./dev check`

**わざとエラーにする。** `data/exams/<試験ID>.json` に `<…>` が残っている間は、次の1件だけを出し、テストにもビルドにも進まない。

> 書きかけの試験です。まだ <…> が N か所残っています（…）。すべて埋めるまで、検証とビルドは通りません

| 案 | 良い点 | 欠点 |
|---|---|---|
| **書きかけだと分かるエラー1件（採用）** | 直す所がすぐ分かる。書きかけの試験がアプリに出ない | 埋めるまでコミットできない |
| 何もしない | 作るものがない | 日付や配分のエラーがいくつも並び、壊れたのか書きかけなのか分からない |
| 警告だけにして、ビルドから外す | すぐコミットできる | 埋め忘れたまま進める。試験がアプリに出ない理由にも気づきにくい |

- 止めるのは `data/exams/<試験ID>.json` だけ。`docs/<試験ID>/` に残った `<…>` は止めない（工程が進むにつれて埋めるため）。`exam.json` と `targets.json` の `<…>` は、その試験で `check_ccar_f.py` を動かしたときにエラーになる。
- 埋めるのは試験ガイドを読めば分かるものなので、工程0の最初に埋めればコミットできる。`data/editions.json` に試験ガイドの URL も要る。
- テストを先に動かすと、失敗14件ほどにこのエラーが埋もれた。そこで `./dev check` の最初に、エラーがあるときだけ表示する検証（`validate.py --errors-only`）を足した。データが正しければ、表示も順番も前と同じ。**CI（`.github/`）には足していない。**

### 2-2. `--exam` を省いたとき

`check_ccar_f.py` と `fetch_sources.py` は、省くと今までどおり `ccar-f` を使い、「--exam がないので ccar-f を使います」と画面に出す（標準エラー出力）。
`docs/ccar-f/` の手順書のコマンドに `--exam` がなく、過去の手順は変えない決まりのため。名前を間違えたときは、必ずエラーになる。

## 3. 過去の3試験の、変更の前と後

### 3-1. 比べ方

1. **本物のデータ**：3試験それぞれで、計画と問題の確認（終了コードも）、集計、`--status`、`--blind`、`--realism`、`--sha`（全問）、`./dev author-status`。ほかに `ccarf-status` と、`./dev check` とその `app/data/`。変更前に控えた出力と、ファイルごとに `diff` した。公式サンプルとの重なりも見るように、試験ガイドのテキスト（`S01.txt`）を置いた。
2. **わざと崩したデータ**：各試験の写しで計画70件と問題60件を崩し、変更前と後の `check_ccar_f.py` に同じものを渡した（1試験で、エラー約140〜160件、警告約55〜90件が出る）。本物のデータでは対象が0問になる、作風の確認のページ（`--user-check-html`）も、12問を確認待ちにして比べた。

### 3-2. 結果

- 本物のデータ：**確認・集計・`--status`・用紙・`app/data/` は、すべて同じ。** 違いは、テストの件数と時間、`--exam` を省いたときのお知らせ、Docker の表示だけ。
- `content/<試験ID>-author` のブランチは、もうない。そのため `author-status` は、前も後も「ブランチがまだありません」で、全問が未作問と出る。`questions_ref` は承認どおり、この名前のままにした。
- 崩したデータ：下の表の5番のほかは同じ。
- e2e は32件すべて成功（前も後も）。6つ目の試験（仮の CCDV-P）を足した使い捨ての写しでも、`./dev check` と e2e が通った。

### 3-3. 意図して変わった所

過去の3試験の今のデータでは、1番のほかは出ない。

| # | どんなとき | 前 | 後 |
|---|---|---|---|
| 1 | `--exam` を省く | 何も言わずに `ccar-f` | お知らせを出して `ccar-f` |
| 2 | 使わない手口がある | 「存在しない名前の誤り（…）を使いません（作問ガイドの「3-2」）」 | 「誤りの手口 nonexistent-feature を使いません（exam.json の banned_traps）」 |
| 3 | `Task tool` の初出の書き方が違う | 「Task ツールの初出に…（G-1.3-a）」 | 「Task tool の初出に…（exam.json の first_mentions）」 |
| 4 | `allowed_tools`（下線つき）が出る | `allowedTools` が出ていると表示 | `allowed_tools` が出ていると表示 |
| 5 | ドロップダウンを使わない試験に、ドロップダウンの問題がある | 型のエラーと、語数の警告 | 型のエラーだけ |
| 6 | CCAR-F・CCDV-F 2612 の計画に、CCAR-P で足した手口4つを書く | エラー | 使える（共通にしたため） |
| 7 | 知らない試験の名前 | `./dev codex` は `ccar-f` として動く。`author-status` は途中まで進んで英語のエラー | 何もせずにエラー。使える試験を並べる |

## 4. 申し送り

### 段階4-1（伝えた。2026-12-24）

- ひな形の JSON は、`<…>` が入ったままで JSON として読めること。数の所も文字列で `"<問題数>"` と書く。
- `exam/README.md` という名前は使わない。`exam.json` の欄は、`words` の `stem_max`・`dropdown_stem`・`dropdown_stem_max` のほかは必須。
- 工程0では、`data/exams/<試験ID>.json` と `data/editions.json` を最初に埋める。

### 段階5-2

- `--status` の「次にやること」は「Codex 作問」「Codex 直し」のまま。新しい流れでは Claude が書くので、`plan_format` で文を分ける。
- `./dev codex` の指示の文は「docs/<試験ID>/batches.md の「3. Codex の手順」に従って」のまま。新しい試験のフォルダにはこのファイルがない（手順は `docs/authoring/` にある）ので、直さないと CCDV-P では使えない。
- 差の ID は計画の側だけを確かめている。問題の `doc_gaps` と `data/doc-gaps/` の突き合わせは、まだない。
- 新しい問い方を使うときは、`tools/exam_config.py` の `ASKS` に足す（`exam.json` に書くだけだと、知らない値としてエラーになる）。
- 見つけた不具合（前からある。直していない）：正解に書いた選択肢が問題にないと、`check_ccar_f.py` がエラーを出さずに落ちる（`KeyError`）。`tools/validate.py` は先にエラーにするので、`./dev check` を通していれば起きない。

### 段階6

- ひな形がそろった状態で、`./dev new-exam` を両方の流れで動かす。`app/authoring-docs` と合わせると、飛ばしていたテスト1件も動き始める。
- CI でも `validate.py --errors-only` を最初に動かすか（書きかけの試験を push したときに、原因が埋もれないように）。
- `docs/ccar-f/` のコマンドに `--exam ccar-f` を足してよければ、`--exam` を必須にできる。過去の手順書に1行足すとき（`approval-3-2.md` の「1-6」）に、合わせてユーザーに聞く。
- `AGENTS.md` の「5」のコマンドの一覧に、`./dev new-exam` を足す（共通の取り決めなので、承認が要る）。
