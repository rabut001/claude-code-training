# codex-088：CCAR-P 2612 の問題を作る（試作：スキル 3.2・3.8 を4問ずつ。うち2問はドロップダウン）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`（ユーザーが `main` から作成する。Codex の実行ルールでは新しいブランチを作れないため）
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

CCAR-P の新しい版（2026/12/07 以降。試験ID `ccar-p-2612`、問題IDの頭は `ccarp2612`）の問題を、CCDV-F 2612 と同じやり方で自作します（`AGENTS.md` の「3-1」、`docs/tasks/claude-004-ccar-p-2612-roadmap.md`）。
これはその最初の試作です。作問ガイド（`docs/ccar-p-2612/authoring-guide.md`）が、この試験でも伝わるかを確かめます。**書きにくかった点、ガイドや計画の分かりにくかった点の報告**も大事な成果です（「作業メモ」）。

CCDV-F 2612 との違い（くわしくは作問ガイド）：

- Professional の試験なので、**他人が作った成果物（設計の説明、設定、ログ、利用状況のグラフなど）を問題文で見せて判断させる**問題が多くなります（「4-1」）。問題文は 50〜110語、選択肢は 10〜35語が目安です。
- 問い方（`ask`）と誤りの手口（`trap`）が増えています（「4-2」「5」）。
- **ドロップダウンの問題**（`type: dropdown`）があります（「4-6」、データの形は `docs/data-format.md` の「2-5」）。この試作では 4 と 8 です。
  - 問題文は「状況 → 要件 → 指示」の順で、**50〜90語**。要件は前半に短い事実の文で書き、最後の指示は作問ガイドの「4-2」の表の**決まった短い文**にします。指示の文に条件（without、while、to stop など）を入れません。
  - 計画の `choices` を `en.choices` にそのまま写し、`rows` を上から順に行 `a`, `b`, … にします。`answer` は `{ "a": "<rows[0].answer>", "b": … }`、`select` は行の数です。
  - 行は 8〜20語で、1行に1つだけ書きます。行の `note` は約15語（20語まで）、`explanation` は 15〜25語です。
  - `ja` は `{ "status": "todo" }` です（和訳は別の作業）。
- 確認ツールは `--exam ccar-p-2612` を付けて動かします。

## 始めかた

`docs/ccar-p-2612/batches.md` の「3. Codex の手順」のとおりです。要点だけ書きます。

```bash
cd ~/repos/claude-code-training.codex
git status --short
git branch --show-current                        # content/ccar-p-2612-author であること
git merge --no-edit app/ccar-p-2612-batches      # 作問ガイド・計画・まとめ資料・確認ツール・この指示書を取り込む
```

- `.cache/ccar-p-2612/sources/S01.txt` がなければ、`./dev py tools/fetch_sources.py --exam ccar-p-2612 S01` で取得します（公式サンプルとの言い回しの重なりを確かめるため）。
- ほかの `app/*` のブランチは取り込みません。

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.2-001` | `plan/d3/ccarp2612-og-3.2-001.json` | single | `saas-tenant` | `architecture` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-3.2-002` | `plan/d3/ccarp2612-og-3.2-002.json` | single | `knowledge-base` | `config` | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarp2612-og-3.2-003` | `plan/d3/ccarp2612-og-3.2-003.json` | single | `eng-platform` | `config` | `direct` | 2 | `most-effective` |
| 4 | `ccarp2612-og-3.2-004` | `plan/d3/ccarp2612-og-3.2-004.json` | **dropdown**（主体） | `fin-services` | `architecture` | `direct` | 2 | `actor` |
| 5 | `ccarp2612-og-3.8-001` | `plan/d3/ccarp2612-og-3.8-001.json` | single | `retail` | `trace` | `symptom` | 2 | `most-effective` |
| 6 | `ccarp2612-og-3.8-002` | `plan/d3/ccarp2612-og-3.8-002.json` | single | `healthcare` | `throughput` | `tradeoff` | 3 | `best-approach` |
| 7 | `ccarp2612-og-3.8-003` | `plan/d3/ccarp2612-og-3.8-003.json` | single | `insurance` | `incident` | `direct` | 2 | `evaluate-proposal` |
| 8 | `ccarp2612-og-3.8-004` | `plan/d3/ccarp2612-og-3.8-004.json` | **dropdown**（YES/NO） | `education` | `throughput` | `symptom` | 2 | `yes-no-effective` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、1〜4 が `3.2 Authentication and Authorization Posture`、5〜8 が `3.8 Production Reliability Controls` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.2.md`、`docs/ccar-p-2612/notes/ts/3.8.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - `symptom` の問題（1、5、8）は、原因を問題文に書きません（計画の `situation` と `avoid`）。8 は「burst」「shorter intervals」、ramp を書きません。
  - 4 の答えの一覧は短い名前なので、それぞれの部品が何かを問題文で説明します。ただし、どの部品が送信のときに認証情報を足すか、トークンの交換をどこで行うかは書きません（計画の `situation`）。指示の文は "For each task, select which component should perform it." の形です。
  - 8 の指示の文は "For each measure, select Yes if it is effective for this problem, or No if it is not." の形です。要件（タグはアップロードから2分以内に必要）は問題文の前半に書きます。
  - テスト用のサンプル問題（`tests/fixtures/questions/ccar-p-2612/`）は書き方の参考にしてかまいませんが、題材と文は使いません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.2-001` | 完了 | 計画どおり。検証・作問確認・check 通過。作問確認の警告なし。 |
| 2 | `ccarp2612-og-3.2-002` | 完了 | 計画どおり。期限のないコピーのリスクを、問文では有効期間を最小化する基準として表現。検証・作問確認・check 通過、作問確認の警告なし。 |
| 3 | `ccarp2612-og-3.2-003` | 完了 | 計画どおり。検証・作問確認・check 通過。作問確認の警告なし。 |
| 4 | `ccarp2612-og-3.2-004` | 完了 | 計画どおり。5行・担当選択。部品の説明と要件を先に示し、交換・送信時の注入の担当は問文に書いていない。検証・作問確認・check 通過、作問確認の警告なし。 |
| 5 | `ccarp2612-og-3.8-001` | 完了 | 計画どおり。再試行の各層と観測値のみを問文に記載。検証・作問確認・check 通過、作問確認の警告なし。 |
| 6 | `ccarp2612-og-3.8-002` | 完了 | 計画どおり。翌朝08:00までの延期が可能と分かるよう、40分の障害の開始を21:00と具体化。検証・作問確認・check 通過、作問確認の警告なし。 |
| 7 | `ccarp2612-og-3.8-003` | 完了 | 計画どおり。検証・作問確認・check 通過、作問確認の警告なし。冪等性の根拠はS01だが、referencesは計画指定のErrorsのみ（下記申し送り）。 |
| 8 | `ccarp2612-og-3.8-004` | 完了 | 計画どおり。5行・Yes 2行／No 3行。原因・burst・shorter intervals・rampは問文に書いていない。解説合計の長さの警告は短縮して解消。検証・作問確認・check 通過、作問確認の警告なし。 |

書きにくかった点、作問ガイドや計画の分かりにくかった点（とくにドロップダウンの問題）があれば、ここに書いてください。

- 2026-12-14 開始時：指定ブランチ・未コミット変更なしを確認し、`app/ccar-p-2612-batches` を fast-forward で取り込んだ。S01 を取得済み。
- 完了位置：8問すべてを1問ずつコミット済み。作問の続きはない。Claudeのレビュー待ち（mainへのマージ前）。
- 成果：3.2を4問、3.8を4問、計8問。singleが6問、dropdownが2問（担当選択5行とYES/NO5行）。すべて英語の自作問題、`ja.status: todo`。和訳・supplementは追加していない。
- 検証：各問で `./dev validate` → `./dev py tools/check_ccar_f.py --exam ccar-p-2612` → `./dev check` を実行。8問コミット後の最終 `./dev check` も成功（159テスト、検証、ビルド）。最終の作問確認はエラー0・警告0、公式サンプルとの重なりの警告なし。
- 残った警告：全体検証の「ccar-p-2612が8問、予定180問」の1件だけ。今回は試作8問の指示なので、そのままとした。

### 作問ガイド・計画への申し送り

- ガイドと8問の計画だけで作問できた。計画・まとめ資料・ガイド自体は変更していない。
- 3.2-002：90日ごとの自動ローテーションも「コピーが永久に有効」の状態を解消できるため、その表現だけでは短命トークンとの差が弱い。計画の短命化・運用負担最小の意図に沿い、問いを「コピーが使える期間を最小化し、手作業を最少にする」とした。今後、計画で許容する有効期間を明示すると、選び分けがさらに明確になる。
- 3.2-004：主体を説明しながら交換・注入の答えを先に明かさない点が難しかった。アプリはセッション開始とclient secretの保持、vaultは登録済み認証情報の保管、CRMは発行と権限決定と説明した。交換する行には「セッション開始前」を入れ、CRMのトークン発行そのものとの区別を明確にした。固定の指示文と行の設計はそのまま使えた。
- 3.8-003：冪等性の根拠は計画・G-3.8-cのとおりS01のみ。計画の`references`はErrorsのみで、冪等性を直接説明する資料がアプリの参考資料欄には出ない。`references`をそのまま写す規則に従ったので、試験ガイドを追加するかはClaude側の計画・レビューで判断してほしい。
- 3.8-004：原因を明かさずにスケジューラ・エラー・利用量を示すと、固定指示を含めても90語以内に収められた。計画の`why`をそのまま行のnoteにすると長くなるため、1行1理由に短縮した。初回の解説合計113語の警告は短縮して解消した。
