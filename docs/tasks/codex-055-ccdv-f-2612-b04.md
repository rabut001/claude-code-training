# codex-055：CCDV-F 2612 の問題を作る（b04：スキル 2.3 の9問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b04 は、スキル 2.3（Configuration and SDLC Integration）の9問です。これで D2 の36問がそろいます。

b03 の指示書（codex-054）の「背景」に書いたことは、このバッチでも同じです（教科書どおりの選択肢を、問題文の事実で誤りにする問題を入れる。誤りの選択肢の値は正しい範囲の中にする）。b04 では 2 と 5 がその形です。

2.3 の差への方針（`docs/ccdv-f-2612/notes/00-exam.md` の「6」の G-2.3）のうち、特に次を守ってください。

- **G-2.3-d（ユーザーが決めた）**：日付のないモデル ID を「動く別名」として扱う文や、「日付付きの ID に替えて固定する」を正解にする文は書きません。5 の誤りの選択肢の「いつも最新のモデルを指す別名」は、特定の ID の話ではなく、一般の別名として書きます。
- **G-2.3-e**：実在のモデル名、状態（deprecated、retired）、日付は書きません。5 の問題文で、非推奨になったことと、60日後に退役することを書きます。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-2.3-001` | `plan/d2/ccdvf2612-og-2.3-001.json` | `coding-agent` | `usage-data` | `symptom` | 1 | `most-effective` |
| 2 | `ccdvf2612-og-2.3-002` | `plan/d2/ccdvf2612-og-2.3-002.json` | `coding-agent` | `requirement` | `direct` | 2 | `best-approach` |
| 3 | `ccdvf2612-og-2.3-003` | `plan/d2/ccdvf2612-og-2.3-003.json` | `ci-automation` | `config` | `symptom` | 2 | `most-effective` |
| 4 | `ccdvf2612-og-2.3-004` | `plan/d2/ccdvf2612-og-2.3-004.json` | `ci-automation` | `trace` | `direct` | 2 | `best-approach` |
| 5 | `ccdvf2612-og-2.3-005` | `plan/d2/ccdvf2612-og-2.3-005.json` | `knowledge-assistant` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 6 | `ccdvf2612-og-2.3-006` | `plan/d2/ccdvf2612-og-2.3-006.json` | `support-chat` | `trace` | `knowledge` | 2 | `root-cause` |
| 7 | `ccdvf2612-og-2.3-007` | `plan/d2/ccdvf2612-og-2.3-007.json` | `ops-agent` | `config` | `direct` | 2 | `best-approach` |
| 8 | `ccdvf2612-og-2.3-008` | `plan/d2/ccdvf2612-og-2.3-008.json` | `fintech-ops` | `eval-results` | `tradeoff` | 2 | `best-approach` |
| 9 | `ccdvf2612-og-2.3-009` | `plan/d2/ccdvf2612-og-2.3-009.json` | `health-notes` | `config` | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccdv-f-2612/d2/`。どれも1つ選ぶ問題で、`subdomain` は `2.3 Configuration and SDLC Integration` です。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/2.3.md`
- 正解の位置（a〜d）は、9問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 設定ファイルは、名前だけでなく役割を言葉で添えます（例：「コミットされる共有のプロジェクト設定」「コミットしない、このプロジェクト用の個人の設定」「デバイス管理で配る管理者の設定」）。ファイル名やパスを覚えていないと解けない問題にしません（作問ガイドの「3-2」）。
  - `symptom` の3問（1・3・9）は、原因を問題文に書きません。1 は「共有の設定は全員に届く」と書かない。3 は「ユーザーの CLAUDE.md は CI にない」と書かない。9 は「CLAUDE.md は上書きではなくつながる」と書かない。
  - 6 は原因を問う問題（`root-cause`）です。正解は原因の説明で、直し方ではありません。
  - 4 の `system/init`、`plugin_errors` は、問題文で見せるデータとして書いてかまいません。誤りの選択肢を、フィールド名の違いだけで退けないようにします。
  - 7 では、範囲の書き方（`^`、`~` など）を選択肢に書きません。「試した major の中の互換のある更新を許す範囲」のように言葉で書きます。
  - 3 と 1 の開発者は、性別の分からない書き方にします（they / their、または the developer、the author）。

## 作業メモ（Codex が書く）
