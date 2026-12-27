# codex-275：Claude Certified Developer – Professional の和訳（h11 の残り11問と、軽い直し11か所）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`fd0363572af0cd5c21cec1ff8a705fffae3d4697`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.1-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-007.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-008.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-004.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-006.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-009.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-003.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-005.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-007.json
data/questions/ccdv-p/d8/ccdvp-og-8.1-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-003.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-002.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-006.json
data/questions/ccdv-p/d6/ccdvp-og-6.1-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-004.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（h11b-1）
- 初めの11問は、同じ問題ID で、いちから作り直した。前の訳は使わず、全部の欄を訳す
- **ただし、一覧の終わりの5問（1.3-003、5.2-002、5.2-006、6.1-003、8.2-004）は、訳し直さない。** 次の表の所だけを直す（案。英文と合わなければ、合う訳にして理由を書く）

| 問題ID | 欄 | 重さ | 今の訳 | 直し方の案 |
|---|---|---|---|---|
| `ccdvp-og-5.2-002` | `question` | 要修正 | レビュー担当者がアプリケーションごとに数件の応答を手作業で採点したところ、その評価点は横ばいでした。 | 「レビュー担当者は、アプリケーションごとに数件の応答を手作業で評価しており、その評価は横ばいでした。」（ふだんから続けている評価。1回だけの採点ではない） |
| `ccdvp-og-5.2-002` | `question` | 任意 | 1つのLLMの採点役が、毎日、各アプリケーションの本番の応答からサンプルを取り、…採点します。 | 「1つのLLMの採点役が、各アプリケーションの本番の応答から毎日抜き出されたサンプルを、そのアプリケーションの評価基準に照らして採点します。」 |
| `ccdvp-og-5.2-002` | `b.text` | 任意 | 最初の確認に使った、人がラベルを付けた応答に、現在の状態のままの採点役を実行し、その一致度を以前の結果と比較する | 「最初の確認に使った、人がラベルを付けた応答を、現在の状態のままの採点役に採点させ、その一致度を以前の結果と比較する」 |
| `ccdvp-og-5.2-006` | `c.text` | 任意 | 採点役の判定を隠して、レポートのサンプルに人が付けたラベルを集め、採点役とそのラベルとの一致度を測定する | 「採点役の判定を隠した状態で、レポートのサンプルに人がラベルを付け、採点役とそのラベルとの一致度を測定する」 |
| `ccdvp-og-5.2-006` | `c.note` | 任意 | 測定した採点役の一致度が対象とするのは、測定に使った種類の出力です。 | 「測定した一致度が当てはまるのは、測定に使った種類の出力です。」 |
| `ccdvp-og-1.3-003` | `explanation` | 任意 | 実行を維持するのは誰かを基準に実行基盤を選びます。 | 「実行を維持しなければならないのは誰かを基準に、実行基盤を選びます。」 |
| `ccdvp-og-6.1-003` | `question` | 任意 | 不具合を修正するエージェントとサポート案件を要約するアプリケーション向けに | 「不具合を修正するエージェントと、サポート案件を…」（読点を足すだけ） |
| `ccdvp-og-6.1-003` | `d.note` | 任意 | 引き続き届けられます | 「それでも届けられます」 |
| `ccdvp-og-6.1-003` | `explanation` | 任意 | カスケードは安いモデルから始めて | 「カスケードはより安いモデルから始めて」 |
| `ccdvp-og-8.2-004` | `explanation` | 任意 | effort を増やし | 「effort を上げ」 |
| `ccdvp-og-8.2-004` | `a.note` | 任意 | コンテナにクローンされていません | 「コンテナに一度もクローンされていません」 |

- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| h11b-1 | 完了 | 16問（全訳11問、指定修正5問11か所） | 0.480／0.490（差 -2.1%） | 4/16（25.0%）／6/16（37.5%） | 初めの11問は新しい英文から全欄を訳し、終わりの5問は指定の11か所だけ修正。全16問が `draft`。目安の外れなし。訳語6件を用語集に追加。訳語の判断と検証結果は下記。 |

- 開始時に未コミットの変更はなく、`app/ccdv-p-batches` の `ea8cd647` を取り込んで実施した。
- 追加した訳語：lead agent（リードエージェント）、backlog（バックログ）、mapping rule（マッピングルール）、tracer（トレーサー）、best effort（ベストエフォート）、orchestration service（オーケストレーションサービス）。
- 訳語の判断：1.4-001 の申し送りには「コンパクション」「ツール結果のクリア」とあるが、用語集の実際の登録は compaction＝「圧縮」、tool result clearing＝「ツール結果の消去」。共通の和訳ルールの用語集に合わせる決まりに従い、全欄で「圧縮」「ツール結果の消去」にそろえた。用語集の既存の登録は変えていない。2.4-008 の index も用語集の「インデックス」に統一した。
- 終わりの5問は、英文に合うことを確認して修正案をすべて採用。指定外の欄の修正なし。英文・正解・補足の変更なし。訳せず残した問題なし。
- 確認：各問を英文と照合。`./dev translate check docs/tasks/codex-275-ccdv-p-translate-h11b.md` は16件で指摘なし。長さの比・最長の割合とも目安内。
- 検証：`./dev check`（315テスト・データ検証・ビルド）合格。`./dev py tools/check_ccar_f.py --exam ccdv-p -q` はエラー0件・警告138件。Docker は初回の和訳チェックでソケットへの接続が権限エラーになったが、再実行では動作し、各チェックはコンテナで実施した。

英文についての申し送り（英文は直さない）：

- なし
