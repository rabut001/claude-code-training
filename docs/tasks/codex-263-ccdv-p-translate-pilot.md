# codex-263：Claude Certified Developer – Professional の和訳（pilot）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`62b829f8f8b857747cb3466e094f2ba4ab6a00ab`
- 最初の1回だけ：ブランチがまだなければ `git switch -c content/ccdv-p-translate app/ccdv-p-batches`

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.1-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-002.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：pilot の1つだけ（7問）
- 足してほしい訳語（`docs/glossary.md`）：次の表。すでにある語は足さず、訳が違うときだけメモを足す（*provider* は今の「モデル提供者」のままで、メモに「提供会社」は教育サービスなど別の会社だけ、と足す。*Auto mode* は今の行のままで、「Yes/No の基準」の行だけを足す。*harness* と *runtime* はそのまま。*coverage* は今の行カバレッジの行を残し、保険の行を足す。*index* は今の行を残し、*index file* を足す）

| 英語 | 訳語 | メモ |
|---|---|---|
| workspace-scoped key／Admin API key | （その）ワークスペース用のキー／Admin API キー | 「ワークスペースキー」は、別の古い種類の名前 |
| coverage（医療保険） | 保険適用 | 「補償」は損害保険の言葉 |
| payer（医療保険） | 保険者 | 「支払者」は通じにくい |
| policy number／exclusions（保険） | 証券番号／免責事由 | |
| referral form／prior authorization | 紹介状／事前承認 | 医療保険の文脈 |
| redline | 赤入れ | 「修正履歴」は、履歴の機能と読める |
| lookup（注文など） | 照会 | 「検索」だと、探す処理に読める |
| title／passage／retrieve | 題名／一節／取得 | search（検索）と一緒に出るとき |
| check／confirm | 検査／確認 | 自動の検査を「確認」にしない |
| hold・pause（支払い）／throttling／alert | 保留／処理速度を落とす制御／アラート | |
| vendor／provider | ベンダー／（モデル）提供者 | 「提供会社」は、教育サービスなど別の会社だけ |
| harness／execution infrastructure／runtime | 実行基盤／インフラ／実行環境 | 訳語の衝突を防ぐ |
| output cap | 出力上限 | 平均の出力の要件には使わない |
| verbatim | 一字一句そのまま | |
| release gating／binding constraint／tracked（評価） | リリースの可否を判定する／実際に制約になっている／評価対象の | |
| index file | インデックスファイル | 検索の index は「インデックス」 |
| freight forwarder | 貨物運送取扱業者 | |
| SRE | SRE | 補足を付ける |
| auto mode／Yes/No の基準 | auto mode／Yes/No で判定する基準 | |
| gap（割合の差）／workload | 差／ワークロード | 「処理」は processing と衝突 |

- 気をつけること：なし（どの回でも同じことと、問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| pilot | 完了 | 7問（単一選択6問・複数選択1問） | 0.465／0.482（差 -3.4%） | 1/6（16.7%）／3/6（50.0%）、差 -33ポイント | 目安の外れなし。単一選択6問なので参考値。指定訳語22行を追加し、provider の既存行のメモを更新。 |

- `content/ccdv-p-translate` がまだなかったため、指示書の初回用の手順で `app/ccdv-p-batches` から作成し、同ブランチを取り込んだ（Already up to date）。開始時の未コミット変更と、この指示書の前回の作業はなかった。
- 一覧の順に7問の問題文・選択肢・note・解説を訳し、英文と照合した。全問 `ja.status: draft`。7問の `ja` 以外の全フィールドは、取り込み時と一致することを確認した。
- 用語集では、既存の provider の訳、Auto mode、harness、runtime、行カバレッジ、検索の index を維持した。指定された語は重複させずに追加した。SRE の行には初出の補足を記載し、問題の `supplement` は変更していない。
- 訳の判断：2.1-003 の relief は、独立した処理能力への切り替えでも負荷そのものが減るとは限らないため、「レート制限の影響を軽減」とした。2.2-002 の promised rate は「処理速度の保証」とし、共有の「制限」とワークスペースごとの「上限」を区別した。2.4-002 の full explanation は、詳しさだけでなく説明の完全さを表す「全容を説明」とした。
- `./dev translate check docs/tasks/codex-263-ccdv-p-translate-pilot.md`：指摘0件。初回に検出された2.2-002 の a.note の、英文にない「しか」は除いた。
- `./dev check`：310テスト・データ検証・ビルド成功。問題数が予定180問に対して7問である警告は、pilot の現状によるもの。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件・警告8件。詳細表示で、7問の英文の問題文が各140語（目安80〜120語、上限140語）である警告7件と、`.cache/ccdv-p/sources/S01.txt` が手元になく公式サンプルとの言い回しの重なりを確認できない警告1件だと確認した。英文・資料は今回の担当範囲外なので変更していない。

英文についての申し送り（英文は直さない）：

- なし
