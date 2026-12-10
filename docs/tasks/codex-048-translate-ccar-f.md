# codex-048：CCAR-F の全180問を和訳する

- 状態：完了
- 担当：Codex
- ブランチ：`content/translate-ccar-f`（作成済み。`main` の `53efd73`（CCAR-F の180問のマージ後）から作り、この指示書だけをコミットしてある）
- 作業フォルダ：`~/repos/claude-code-training.codex`（Codex 用の worktree）
- 前提：`AGENTS.md`、`docs/data-format.md`、`docs/translation-guide.md`、`docs/glossary.md` を読んでいること。進め方は `docs/tasks/codex-005-translate-ccar-p.md`（CCAR-P の和訳）と同じです

## 背景

CCAR-F の180問は、作問・レビュー・ユーザーによる作風の確認がすべて終わり、`main` にマージしました。`ja` はまだすべて `todo` です。
これを和訳すると、3つの試験の588問がすべて訳済みになります。
（「1つのブランチでは1つの作業」の「1つの作業」は、今回は「CCAR-F の和訳」です）

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status                        # 変更が残っていないことを確認する
git switch content/translate-ccar-f
git log --oneline -3              # 先頭がこの指示書のコミットであることを確認する
```

- 前の作業ブランチ `content/ccar-f-author` は `main` にマージ済みです。そのままにしておいてかまいません（削除はユーザーが判断します）。
- 作業の途中で `main` が更新されたら、`git merge main` で取り込みます。

## やること

CCAR-F の5分野の `ja` を埋め、`ja.status` を `draft` にします。**上から順に**進めます（本番での配分が大きい順）。

| 順 | 分野 | 配分 | 問題数 | 内訳 |
|---|---|---|---|---|
| 1 | d1 エージェントのアーキテクチャとオーケストレーション | 27% | 49 | single 43、multi 6 |
| 2 | d3 Claude Codeの設定とワークフロー | 20% | 36 | single 35、multi 1 |
| 3 | d4 プロンプトエンジニアリングと構造化出力 | 20% | 36 | single 33、multi 3 |
| 4 | d2 ツール設計とMCPの統合 | 18% | 32 | single 29、multi 3 |
| 5 | d5 コンテキスト管理と信頼性 | 15% | 27 | single 25、multi 2 |
| | **合計** | | **180** | **single 165、multi 15** |

- 和訳のしかたは `docs/translation-guide.md` に従います。特に「1. いちばん大事なこと」（ヒントを足さない、選択肢の長さのバランスを崩さない、意味を変えない）を守ってください。
- 訳語は `docs/glossary.md` に合わせます。CCDV-F・CCAR-P で追加した訳語も使い、試験をまたいで訳語をそろえます。新しく訳した用語は glossary に追記します。分野名の訳は `data/exams/ccar-f.json` の `name.ja` に合わせます。
- 訳の例は、和訳済みの `data/questions/ccdv-f/` と `data/questions/ccar-p/` です。
- `en`、ID、正解、`scenario`、`subdomain`、`tags` など、`ja` 以外のフィールドは変更しません（13用語の `supplement` を足すことだけは例外です。下の「用語の補足（13用語）」）。CCDV-F・CCAR-P の問題も変更しません（訳語の不統一に気づいたら、直さずに作業メモに書きます）。
- `reviewed` は付けません（ユーザーが確認してから付けます）。

### CCAR-F でこれまでの2試験と違うところ

- **問題はこのプロジェクトで書いたもの**です（`AGENTS.md` の「3-1」）。和訳の方針は CCDV-F・CCAR-P と同じで、`en` は変えません。誤りや紛らわしい書き方に気づいたら、`en` も訳も直さずに、作業メモに問題 ID と内容を書きます（Claude Code がレビューの流れで直します）。
- **全180問に `en.explanation` があります。** `ja.explanation` も訳します（です・ます調）。各選択肢の `note`（理由）も、すべて訳を空にしません。
- **問題はシナリオ（`scenario`、s1〜s6）に属しています。** シナリオの説明はアプリが `data/exams/ccar-f.json` から表示するので、問題文の訳にシナリオの説明を足しません。
- **問題文は約90語に収まるように、条件を詰めて書いてあります。** 数値、割合、件数、「すでに〜している」「〜では直らなかった」などの条件は、誤りの選択肢を退ける決め手になっていることが多いので、落としたり、まとめたりせずに訳してください。
- **選択肢は、正解と誤りの長さをそろえて書いてあります。** 訳でも、正解の選択肢と `note` だけを丁寧に訳して長くしないでください。
- **2つ選ぶ問題（15問、すべて `select` は 2）は、問いが "Which TWO …?" の形です。** `docs/translation-guide.md` の「2. 文体」と CCDV-F の訳に合わせ、「…を2つ選んでください。（2つ選択）」の形にします。
  - 例：「Which TWO changes should the team make?」→「チームが行うべき変更を2つ選んでください。（2つ選択）」
- **フックのイベント名（`PreToolUse`、`PostToolUse`、`Stop` など）、設定のキー（`disallowedTools`、`permissionDecision` など）、ツール名（`get_customer`、`process_refund` など）、CLI のフラグ（`claude -p` など）は英語のまま**です（「3. 英語のまま残すもの」）。原文でバッククォートに囲まれていない識別子も、訳さずに残します。

### 原文の誤りや、補足が必要そうな問題

- 説明が足りない・紛らわしい問題があっても、**`supplement` は書きません**。作業メモに「補足の候補」として、問題 ID と理由を書いてください。補足の文面はユーザーが確認してから決めます（`docs/data-format.md` の「2-4」）。
- **例外として、CCDV-F で補足を付けた13用語は、ユーザーの承認済みなので、確認を待たずに補足を付けます。** 下の「用語の補足（13用語）」に従ってください。
- 13用語以外で、名前だけでは意味が分かりにくい英語の用語・略語に気づいたら、補足は書かずに、作業メモに用語と問題 ID を書きます。

### 用語の補足（13用語）

対象の用語：temperature、few-shot、top_p、p95、p99、OCR、SKU、CI、I/O、base64、extended thinking、Plan mode、Headless mode

- **進め方と文面は codex-005 と同じです。** 日本語・英語とも、CCDV-F の問題の `supplement` にある各用語の説明をそのまま使い、言い回しを変えたり、説明を足したりしません。
- **対象の問題**：和訳した `ja` の問題文・選択肢・理由（`note`）・解説のどこかに、その用語が出てくる問題です。補足そのものに出てくる用語で、対象を増やしません。別の単語の一部に含まれているだけのものは対象にしません。
- Claude Code が `en` を数えた目安です（訳で数え直してください）。
  - **CI**：26問（d4 12、d3 8、d2 4、d1 2）。シナリオ s5（継続的インテグレーションでの Claude Code）の問題が中心です。"CI/CD" も CI として数えます。
  - **Plan mode**：4問（すべて d3）。原文では小文字の "plan mode" です。同じ用語として扱います。
  - **few-shot**：1問（d4）。
  - ほかの10用語は、原文に見当たりませんでした。
- 1つの問題に複数の用語が出てくる場合は、CCDV-F と同じく、各用語の説明を1つの `supplement` にまとめます。
- 補足は、その分野の和訳と同じコミットに含めます。作業メモには、分野ごとに、用語ごとの補足を付けた問題数を書きます。最後に、全体の「用語 → 問題 ID」の一覧も書きます。

### 並行作業での注意

- 変更してよいのは、`data/questions/ccar-f/`、`docs/glossary.md`、この指示書の「状態」と「作業メモ」だけです。
- `docs/ccar-f/`（計画・レビューの記録・`verdicts.json` など）は Claude Code の担当です。読んでかまいませんが、変更しません。
- `app/`、`schema/`、`tools/`（`import_*.py` を除く）、`tests/` は Claude Code の担当です。`./dev check` がこれらの側の理由で失敗したら、直さずに作業メモに書いて、ユーザーに伝えてください。
- `./dev serve` でアプリを確認する場合は、worktree の `.env` のとおり **8001番**（http://localhost:8001）を使います。

## 確認

各分野を終えるたびに、次の3つを実行します。

```bash
./dev check
./dev validate --strict-counts
./dev py tools/check_ccar_f.py
```

- `check_ccar_f.py` はエラー0件で通ること。警告は、前からある `ccarf-og-1.1-003`（問題文が103語）の1件だけのはずです。
  - 訳した問題は、`--status` で「Claude 再レビュー」と表示されることがあります。これはレビューの記録（ファイルの sha256）とファイルが変わったためで、Claude Code が対応します。気にせずに進めてください。
- 加えて、codex-005 と同じように、変更前の全588問を `.cache/` に保存しておき、**訳した問題の `ja` と `supplement` 以外のフィールドが変わっていないこと**、**`supplement` が13用語の説明だけでできていて、CCDV-F の文面と一致していること**、**他の問題（CCDV-F、CCAR-P、未着手の分野）がバイト単位で変わっていないこと**を照合してください。

**完了の条件**：CCAR-F の180問がすべて `draft`（3つの試験の588問すべてが訳済み）で、上の確認がすべてエラー0件で通ること。

## コミット

- **分野ごとに1コミット**にします（例：「CCAR-F d1 を和訳（49問）」）。
- 各コミットの前に、上の「確認」を通します。
- 利用枠の上限などで、分野の途中で止まった場合：訳したファイルは作業フォルダに残っています。再開したら、その分野で `ja.status` が `todo` のままの問題から続け、分野が終わってから1回でコミットします。
- この指示書の「状態」と「作業メモ」の更新も、このブランチでコミットします。分野が終わるたびに、下の表の「状態」も更新してください。
- push と `main` へのマージはしません。5分野がすべて終わったら、ユーザーにマージを依頼します。
- 途中の分野まででマージしたいとユーザーから言われたら、その時点までのコミットでマージを依頼してかまいません。

## 作業メモ（Codex が書く）

| 順 | 分野 | 状態 | 問題数 | コミット | メモ |
|---|---|---|---|---|---|
| 1 | d1 | 完了 | 49 | `0bb7087` | 全問draft、指定3検証・原本照合成功。CI 2問に補足 |
| 2 | d3 | 完了 | 36 | `80ad1c0` | 全問draft、指定3検証・原本照合成功。CI 8問、Plan mode 4問に補足 |
| 3 | d4 | 完了 | 36 | `04fcbb6` | 全問draft、指定3検証・原本照合成功。CI 12問、few-shot 1問に補足 |
| 4 | d2 | 完了 | 32 | `269922c` | 全問draft、指定3検証・原本照合成功。CI 4問に補足 |
| 5 | d5 | 完了 | 27 | 本コミット「CCAR-F d5 を和訳（27問）」 | 全問draft、指定3検証・原本照合成功。用語の補足対象なし |

### 共通の確認方法

- 開始時HEADは `35830c5`。`git merge main` は `Already up to date.`。指示書の開始時履歴の記述より進んでおり、レビューsha256からjaとsupplementを除く変更も取り込み済みだった。
- 変更前の全588問を `.cache/ccarf-translate-original/data/questions/` に保存した。`.cache/ccarf_translate.py audit` で、訳した問題のja・supplement以外の不変、他試験と未着手問題のバイト単位の不変、選択肢ID・順序、全理由・解説の存在、複数選択の文末、バッククォートの内容、13用語の対象と補足文面を確認する。
- 承認済み13用語の日英の定義は `.cache/bulk-term-definitions.json` を使い、13用語すべてがCCDV-Fのsupplementの文面と一致することを確認した。補足の対象判定には問題文・選択肢・理由・解説を含め、補足自身は含めない。
- 数値と識別子の欠落候補・文末表記は `.cache/ccarf_quality.py` で確認する。作業用のスクリプトと訳文の小分けファイルは `.cache/` に保存（管理対象外）。

### d1（2026-12-10）

- 49問（single 43、multi 6）の問題文・全選択肢・全理由・全解説を和訳し、draftにした。4問程度ずつファイルに保存し、再開位置を更新した。
- `./dev check` 成功（108テスト、検証、ビルド）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py` はエラー0件・既存の103語の警告1件。全588問との原本照合、`git diff --check` も成功。
- 数値・識別子の欠落は見つからなかった。機械確認が挙げた `ccarf-og-1.6-003` の2.4 million／4.2 millionは240万／420万と訳しており同値。
- 用語の補足：CI 2問（`ccarf-og-1.5-007`、`ccarf-og-1.6-007`）、ほか12用語は0問。
- 補足の候補（未追加）：ストラングラー方式のラッパー（`ccarf-og-1.3-006`）。移行方式の名称だけでは意味が分かりにくいため記録。承認済み13用語以外の補足は書いていない。原文の明らかな誤りは見つからなかった。
- glossaryにstrangler wrapper、in-place rewrite、line coverageを追加。担当外のファイルは変更していない。pushとmainへのマージは行っていない。

### d3（2026-12-10）

- 36問（single 35、multi 1）の問題文・全選択肢・全理由・全解説を和訳し、draftにした。4問ずつ保存した。CCAR-Fは計85問draft。
- `./dev check` 成功（108テスト、検証、ビルド）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py` はエラー0件・既存の警告1件。全588問との照合、数値・識別子の確認、`git diff --check` も成功。
- 用語の補足：CI 8問（`ccarf-og-3.1-005`、`ccarf-og-3.1-006`、`ccarf-og-3.6-001`〜`ccarf-og-3.6-006`）、Plan mode 4問（`ccarf-og-3.4-001`、`ccarf-og-3.4-002`、`ccarf-og-3.4-003`、`ccarf-og-3.4-005`）、ほか11用語は0問。
- 補足の候補（未追加）：ADR（`ccarf-og-3.6-006`）。略語だけでは意味が分かりにくいため記録。原文の明らかな誤りは見つからなかった。
- glossaryにmonorepo、frontmatter、factory、accessorを追加。原文の小文字のplan modeも同じ用語としてPlan modeと表記し、承認済み補足を付けた。

### d4（2026-12-10）

- 36問（single 33、multi 3）の問題文・全選択肢・全理由・全解説を和訳し、draftにした。4問ずつ保存した。CCAR-Fは計121問draft。
- `./dev check` 成功（108テスト、検証、ビルド）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py` はエラー0件・既存の警告1件。全588問との照合、数値・識別子の確認、`git diff --check` も成功。
- 用語の補足：CI 12問（`ccarf-og-4.1-001`〜`ccarf-og-4.1-006`、`ccarf-og-4.2-002`、`ccarf-og-4.4-001`、`ccarf-og-4.5-001`、`ccarf-og-4.6-001`、`ccarf-og-4.6-002`、`ccarf-og-4.6-006`）、few-shot 1問（`ccarf-og-4.2-001`）、ほか11用語は0問。
- 補足の候補（未追加）：ISO 8601、ISO 4217（ともに `ccarf-og-4.3-006`）。規格番号だけでは表す形式が分かりにくいため記録。原文の明らかな誤りは見つからなかった。
- glossaryにenum、fallback、hunk、docstringを追加。

### d2（2026-12-10）

- 32問（single 29、multi 3）の問題文・全選択肢・全理由・全解説を和訳し、draftにした。4問ずつ保存した。CCAR-Fは計153問draft。
- `./dev check` 成功（108テスト、検証、ビルド）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py` はエラー0件・既存の警告1件。全588問との照合、数値・識別子の確認、`git diff --check` も成功。
- 用語の補足：CI 4問（`ccarf-og-2.3-006`、`ccarf-og-2.4-001`、`ccarf-og-2.4-004`、`ccarf-og-2.4-005`）、ほか12用語は0問。
- 補足の候補（未追加）：DOI（`ccarf-og-2.3-005`）。略語だけでは意味が分かりにくいため記録。原文の明らかな誤りは見つからなかった。
- glossaryにarchitecture decision record、incident postmortem、chargebackを追加。

### d5（2026-12-10）

- 27問（single 25、multi 2）の問題文・全選択肢・全理由・全解説を和訳し、draftにした。4問程度ずつ保存した。CCAR-F全180問がdraftになった。
- `./dev check` 成功（108テスト、検証、ビルド）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py` はエラー0件・既存の警告1件。全588問との照合、数値・識別子の確認、`git diff --check` も成功。
- 用語の補足：13用語すべて0問。
- 補足の候補（未追加）：lost in the middle（`ccarf-og-5.1-004`）。現象名だけでは意味が分かりにくいため記録。原文の明らかな誤りは見つからなかった。
- glossaryにcall graph／call chain、manifest、stratified random sampling、lost in the middleを追加。全分野の見直しでnotice period、governing law、liability cap、payment intent、partial captureも追加した。

### 最終確認

- CCAR-F全180問（single 165、multi 15）がdraft。3試験の全588問が訳済みで、reviewedは付けていない。複数選択15問はすべて「2つ選んでください。（2つ選択）」で、selectと一致する。
- CCAR-Fの全問題文、全735選択肢、全735理由、全180解説を和訳。選択肢は句点なし、理由はです・ます調で句点あり。シナリオ説明は追加していない。
- 全588問の原本と照合し、CCAR-Fのja・supplement以外は不変、CCDV-F180問とCCAR-P228問はバイト単位で不変。問題ID、原文、正解、scenario、subdomain、tagsなどを変更していない。担当外の管理ファイルも変更していない。
- `.cache/ccarf_quality.py` による数値・識別子の欠落候補は2問のみ。`ccarf-og-1.6-003` の2.4／4.2 millionを240万／420万、`ccarf-og-5.4-001` の1.1-million-lineを110万行と訳した同値の換算で、欠落ではない。バッククォートの内容・出現回数は全フィールドで一致する。
- `.cache/ccarf_balance.py` で原文に対する訳文の文字数比を正解・誤答別に確認し、比率差の大きい9問も見直した。識別子・設定式を英語のまま保つための長さの差はあるが、正解だけへの追加説明や誤答の条件の省略は見つからなかった。
- 補足は31問（CI 26問、Plan mode 4問、few-shot 1問）。承認済み13用語のCCDV-Fの日英説明の連結だけで構成され、該当する訳文のある問題にだけ付いている。他の用語の補足は書いていない。追加候補は各分野のメモに記録した。
- 各分野の終了時に指定3検証を実行し、すべてエラー0件。CCAR-Fチェックの警告は既存の `ccarf-og-1.1-003`（103語）の1件だけ。レビュー記録は変更していない。
- d1 → d3 → d4 → d2 → d5の順で、分野ごとに1コミット。pushとmainへのマージは行わず、ユーザーの確認・マージに引き渡す。翻訳の再開は不要。

### 用語 → 問題 ID（全体）

- CI（26問）：`ccarf-og-1.5-007`、`ccarf-og-1.6-007`、`ccarf-og-2.3-006`、`ccarf-og-2.4-001`、`ccarf-og-2.4-004`、`ccarf-og-2.4-005`、`ccarf-og-3.1-005`、`ccarf-og-3.1-006`、`ccarf-og-3.6-001`、`ccarf-og-3.6-002`、`ccarf-og-3.6-003`、`ccarf-og-3.6-004`、`ccarf-og-3.6-005`、`ccarf-og-3.6-006`、`ccarf-og-4.1-001`、`ccarf-og-4.1-002`、`ccarf-og-4.1-003`、`ccarf-og-4.1-004`、`ccarf-og-4.1-005`、`ccarf-og-4.1-006`、`ccarf-og-4.2-002`、`ccarf-og-4.4-001`、`ccarf-og-4.5-001`、`ccarf-og-4.6-001`、`ccarf-og-4.6-002`、`ccarf-og-4.6-006`
- Plan mode（4問）：`ccarf-og-3.4-001`、`ccarf-og-3.4-002`、`ccarf-og-3.4-003`、`ccarf-og-3.4-005`
- few-shot（1問）：`ccarf-og-4.2-001`
- temperature、top_p、p95、p99、OCR、SKU、I/O、base64、extended thinking、Headless mode：該当なし（それぞれ0問）。

### 追加6用語の補足（2026-12-10、ユーザー承認済み・完了）

- チャットで6用語の説明案を提示し、ユーザーから「いずれも提案いただいたものでOKです。補足として追加してください」と承認を受けた。提示した日本語の本文をそのまま使い、見出しをプレーンテキストの用語ラベルにした。同じ内容の英訳も追加した。出典リンクはこのメモに記録し、問題のreferencesや原文には変更を加えていない。
- CCAR-Fの全180問で、jaの問題文・選択肢・理由・解説に対象用語があるかを確認し、該当する5問のsupplementだけを追加・更新した。補足自身や出典の用語から対象を増やしていない。ISO 8601とISO 4217は1問の補足にまとめ、ADRの問題にあったCIの補足は日英とも一字一句そのまま残した。
- 用語は延べ6件、問題は5問。分野別はd1・d2・d3・d4・d5が各1問。補足のあるCCAR-Fの問題は31問から35問になった。
- 開始時HEADは `9d12d83`、`git merge main` は `Already up to date.`。変更前の全588問を `.cache/ccarf-extra6-original/questions/` に保存した。`.cache/ccarf_extra6.py verify` で、対象5問のsupplement以外が不変、対象外583問はバイト単位で不変、既存のCIの補足が保持されていることを照合した。追加した日英の説明は `.cache/ccarf-extra6-terms.json`、対象一覧は `.cache/ccarf-extra6-report.json` に保存（管理対象外）。
- `./dev check` 成功（108テスト、検証、ビルド）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py` はエラー0件・既存の `ccarf-og-1.1-003` の103語の警告1件。`git diff --check` も成功。3試験588問はすべてdraftのまま、問題文・選択肢・理由・解説・原文・正解・IDは変更していない。
- 各分野の「補足の候補（未追加）」と、最終確認にある候補の記述は、翻訳完了時点の記録。今回その6用語はすべて対応した。pushとmainへのマージは行っていない。

| 用語 | 問題ID |
|---|---|
| ストラングラー方式のラッパー | `ccarf-og-1.3-006` |
| ADR | `ccarf-og-3.6-006` |
| ISO 8601 | `ccarf-og-4.3-006` |
| ISO 4217 | `ccarf-og-4.3-006` |
| DOI | `ccarf-og-2.3-005` |
| lost in the middle | `ccarf-og-5.1-004` |

説明を確認した資料（チャットで説明案を提示した際に参照）：

- ストラングラー方式のラッパー：[Microsoft — Strangler Fig pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)
- ADR：[AWS — Architectural decision record process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html)
- ISO 8601：[ISO — Date and time format](https://www.iso.org/iso-8601-date-and-time-format.html)
- ISO 4217：[ISO — Currency codes](https://www.iso.org/iso-4217-currency-codes.html)
- DOI：[DOI Foundation — What is a DOI?](https://www.doi.org/the-identifier/what-is-a-doi/)
- lost in the middle：[Liu et al. — Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172)
