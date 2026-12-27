# codex-404：Claude Certified Architect – Foundations（v1.2）の和訳（b04〜b06 の10問）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccar-f-2612`
- ブランチ：`content/ccar-f-2612-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex-ccar-f-2612`
- 取り込むブランチ：`app/ccar-f-2612-batches`
- 渡したときのコミット：`027ef64568d80ee9ea4b5b6ab135b7e86c7f32f6`
- 最初の1回だけ：なし（ブランチは作ってある）

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccar-f-2612/d2/ccarf2612-og-2.1-009.json
data/questions/ccar-f-2612/d2/ccarf2612-og-2.2-003.json
data/questions/ccar-f-2612/d2/ccarf2612-og-2.4-001.json
data/questions/ccar-f-2612/d4/ccarf2612-og-4.1-005.json
data/questions/ccar-f-2612/d4/ccarf2612-og-4.4-004.json
data/questions/ccar-f-2612/d4/ccarf2612-og-4.6-007.json
data/questions/ccar-f-2612/d5/ccarf2612-og-5.1-004.json
data/questions/ccar-f-2612/d5/ccarf2612-og-5.1-006.json
data/questions/ccar-f-2612/d5/ccarf2612-og-5.1-007.json
data/questions/ccar-f-2612/d5/ccarf2612-og-5.6-004.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：b04 は 2.1-009〜2.4-001 の3問、b05 は 4.1-005〜4.6-007 の3問、b06 は 5.1-004〜5.6-004 の4問
- 足してほしい訳語（`docs/glossary.md`）：なし
- 気をつけること：なし（`docs/ccar-f-2612/review/translation-notes.md` の「1」「2」を見る）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| b04 | 完了 | 3問（累計3問） | 0.479／0.501（差 -4.4%） | 0/3／1/3（-33ポイント） | 10問未満のため長さは参考値。コード検索、ハンドラー、スタックトレース、個人アクセストークン、環境変数展開を用語集に追記。2.2-003 の *may not pass* は、クライアントがモデルにプロトコルエラーを渡さない場合があるという可能性として訳した。 |
| b05 | 完了 | 3問（累計6問） | 0.463／0.483（差 -4.1%） | 1/6／2/6（-17ポイント） | 10問未満のため長さは参考値。サービス基本契約、別紙、法域、商取引の契約当事者としての供給者を用語集に追記。4.6-007 は1回の実行がコードとテストの両方を書いたという関係を保った。 |
| b06 | 完了 | 4問（累計10問） | 0.446／0.456（差 -2.0%） | 2/10／4/10（-20ポイント） | 長さの目安の外れなし。選別ステップ、ツール定義、節の見出し、異論のある、を用語集に追記。5.6-004 の *wording* は出典が値をどう述べるかという「表現」とし、*agreed* は「一致している」で統一した。 |

- 指定10問の `ja` を `draft` にした。全問を英文と照合して読み直した。英文・正解・補足は変更していない。
- 各バッチで `./dev translate check`、`./dev check`（326テスト・検証・ビルド）、`./dev py tools/check_ccar_f.py --exam ccar-f-2612 -q` を実行し、すべて終了コード0。和訳チェックの指摘と長さの目安の外れはなし。
- 既存の警告は残る：通常の検証では CCDV-P が0問という警告1件、作問計画のチェックでは警告21件。エラーは0件。

英文についての申し送り（英文は直さない）：

- なし
