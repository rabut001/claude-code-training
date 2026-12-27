# codex-277：Claude Certified Developer – Professional の和訳（残りの1回目：分野1の前半）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`2bd3b4371518215e60ec3e52b18a97409e9385a5`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.1-001.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-006.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-007.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-008.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-009.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-001.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-004.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-005.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-006.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-007.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-008.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-001.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-004.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-005.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r1-1）
- どれも、初めて訳す
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r1-1 | 完了 | 19問（1つ選ぶ18問・複数選ぶ1問） | 0.518／0.498（差 +4.0%、目安内） | 3/18（16.7%）／2/18（11.1%）（約 +6ポイント、目安内） | 全問 `draft`。英文と全欄を照合。残した目安の外れなし。用語表に18項目追加。訳の判断と検証結果は下記。 |

### 作業内容・判断

- 指定の19問の `ja` を初めて訳した。問題の `ja` 以外（`supplement` を含む）は変更していない。「注意」の受け渡しはなし。
- 用語表に追加した18項目：main agent、agent team、message stream、fork（セッション）、dynamic workflow、file checkpointing、rewind、session store、durable storage、durable queue、permission callback、shutdown grace period、data feed、memory store、handoff note、threshold compaction、orchestrator-workers、cache entry。
- `ccdvp-og-1.1-008` の source files は、フォルダーからレポートを作り、用語の定義を比較する文脈なので「資料ファイル」とした。ソースコードのファイルとは限定していない。
- `ccdvp-og-1.3-002` の counts は「数値」とした。エントリーの件数と読まれない形にし、問題文・選択肢には `usage.iterations` の中身の説明を加えていない。
- 作業開始時のブランチは指示どおりで、未コミット変更はなかった。取り込み済みコミットは `dbb8d2d4188f0afe640031aed34243c485f0877f`。作業中に取り込み元のブランチが進んだため、変更範囲の確認はこの固定した取り込み済みコミットを基準に行った。

### 検証

- Docker は `/var/run/docker.sock` の接続権限で使用不可。AGENTS.md の代替手順に従い、Linux 側の `python3` で実行した。
- `python3 tools/author_translate.py check docs/tasks/codex-277-ccdv-p-translate-r1.md`：19問、指摘0件。長さの目安は上表のとおり。
- `./dev check` 相当の4コマンドを順に実行：`python3 tools/validate.py --errors-only`、`python3 -m unittest discover -s tests`（315テスト成功）、`python3 tools/validate.py`、`python3 tools/build.py`。すべて成功。
- `python3 tools/check_ccar_f.py --exam ccdv-p -q`：終了コード0、エラー0件、警告138件。英文・計画は担当範囲外のため変更していない。
- 取り込み済みコミットと JSON を比較し、19問がすべて `draft` で、問題の `ja` 以外に差分がないことを確認した。ファイルの変更範囲も、指定の19問・この指示書・用語表だけであることを確認した。
- `git diff --check`：成功。

英文についての申し送り（英文は直さない）：

- なし
