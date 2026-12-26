# codex-268：Claude Certified Developer – Professional の和訳（gate3a。関門③で先に見せる20問）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`7e0ef2a9401bb2b99ae077ae2de2e7618ac10bba`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.1-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-006.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-006.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-001.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-005.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-007.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-003.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-004.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-005.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-006.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-006.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-002.json
data/questions/ccdv-p/d6/ccdvp-og-6.1-003.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-001.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-006.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-004.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：gate3a-1 は D1〜D4 の12問（1.1-004〜4.2-006）、gate3a-2 は D5〜D8 の8問（5.1-006〜8.2-004）
- 足してほしい訳語（`docs/glossary.md`）：次の表

| 英語 | 訳語 | メモ |
|---|---|---|
| precision | 適合率 | 検索や評価の文脈 |
| false-positive rate | 偽陽性率 | |
| groundedness | グラウンデッドネス（groundedness） | 問題文の初出だけ英語を添える。2回目からは「グラウンデッドネス」 |
| confidence interval | 信頼区間 | |
| Cohen's kappa | コーエンのカッパ係数 | 2回目からは「カッパ係数」 |
| stratified sample | 層化サンプル | |
| cascade / router | カスケード / ルーター | モデルの使い分けの設計 |
| BM25 | BM25 | 補足だけで説明する |

- 気をつけること：どれも、難しい形に作り直した問題。専門用語や欄の名前の意味を、訳で説明しない（問うている知識を教えることになる）。問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| gate3a-1 | 完了 | 12問（single 11問・multi 1問） | 0.570／0.536（差+6.3%） | 1/11（9.1%）／2/11（18.2%） | 選択肢を全件照合。比の目安±6%を0.3ポイント超過。アーカイブ・リランキングなどの訳語や日本語の構文による差で、誤りの選択肢の情報欠落は認めなかったため、長さ調整はしない。指定の訳語8行と retriever・tool search tool を用語集に追記。4.1-003 a.note の機械指摘は「正しかった」の「しか」を拾った誤検知。 |
| gate3a-2 | 完了 | 8問（累計20問、single 19問・multi 1問） | 累計0.524／0.514（差+2.0%） | 累計2/19（10.5%）／4/19（21.1%） | 全20問を英文と照合。累計は両方の目安内。intent・noise・grader・code reviewer を用語集に追記。8.2-003 d.note の機械指摘も「正しかった」の「しか」による誤検知。 |

英文についての申し送り（英文は直さない）：

- なし

### 検証と進み具合

- gate3a-1：`./dev translate check`（12問累計）、`./dev check`（315テスト・データ検証・ビルド）、`./dev py tools/check_ccar_f.py --exam ccdv-p -q` を実行。すべて終了コード0。計画の検証はエラー0件・警告131件。
- `docker info` はソケットの権限エラーだったため、当初はPython直接実行でも検査した。その後 `./dev check` が起動できたので、上記の指定コマンドですべて検証した。

- gate3a-2：`./dev translate check`（20問累計）、`./dev check`（315テスト・データ検証・ビルド）、`./dev py tools/check_ccar_f.py --exam ccdv-p -q` を実行。すべて終了コード0。計画の検証はエラー0件・警告131件。機械検査の指摘は前記の誤検知2件。
- 変更範囲を取り込んだ `app/ccdv-p-batches` のコミット `1736e6ea` と比較し、一覧20問は `ja` のみ、ほかはこの指示書の「状態」「作業メモ」と `docs/glossary.md` のみであることを確認。全問 `draft`。英文・正解・補足の変更なし。
- 訳せない問題、保留した訳、英文の誤り・紛らわしさの申し送りはなし。第1バッチの長さの比の超過は記録のとおり残すが、最終累計には目安の外れなし。

- 和訳のコミット：gate3a-1 は `9900b156`、gate3a-2 は `66f9afd6`。push と main へのマージは行っていない。
