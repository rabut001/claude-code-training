# codex-264：Claude Certified Developer – Professional の和訳を直す（pilot、1回目）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`cc4372e44b1abd1d4e354cb1ed9a904766a1b712`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.1-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-002.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。種類が「英文の変更」の行は、その欄の全部を訳し直す。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-2.1-001` | d.note | 直訳調 | 任意 | Degrade each job by what it can tolerate | それぞれの仕事が許容できることに応じて機能を縮退させます。 | それぞれの仕事がどこまで許容できるかに応じて、機能を縮退させます。 |
| 2 | `ccdvp-og-2.1-002` | b.note | 誤訳 | 要修正 | during each burst | 呼び出しが集中するたびに | 下書きを返さない呼び出しが集中するたびに（呼び出しの量で作動すると読める） |
| 3 | `ccdvp-og-2.1-003` | question | 誤訳 | 要修正 | Which TWO changes would each give the interactive applications relief? | それぞれ単独で対話型アプリが受けるレート制限の影響を軽減できる変更を2つ選んでください。（2つ選択） | 対話型アプリの状況を、それぞれ単独で改善できる変更を2つ選んでください。（2つ選択）。「それぞれ単独で」が「対話型アプリが受ける」にかかって読める。英文の *relief* は「レート制限の影響」に限っていない |
| 4 | `ccdvp-og-2.1-003` | d.text | 直訳調 | 任意 | run them later in the day when demand has dropped | その日のうちに需要が下がってから実行する | 需要が下がってから、同じ日のうちに実行する |
| 5 | `ccdvp-og-2.2-001` | c.note | 直訳調 | 任意 | Relieve the limit that is full | 使用量が制限に達している箇所を軽減します。 | 使い切りそうな制限の使用量を減らします。（*limit* を「箇所」にしない） |
| 6 | `ccdvp-og-2.2-001` | explanation | 直訳調 | 任意 | lowers use of the limit that is full; savings on a limit with room to spare do not help | 使用量が制限に達している箇所の使用量を減らす変更を行った場合だけです。余裕のある箇所で使用量を減らしても、改善にはつながりません。 | スループットが上がるのは、使い切りそうな制限の使用量を減らす変更を行った場合だけです。余裕のある制限の使用量を減らしても、改善にはつながりません。 |
| 7 | `ccdvp-og-2.4-001` | a.text | 直訳調 | 任意 | a passage written in formal terms can be matched to a question asked in factory-floor words | 正式用語で書かれた一節を現場の言葉で尋ねた質問と対応付けられるように | 正式用語で書かれた一節を、現場の言葉で尋ねた質問と対応付けられるように |
| 8 | `ccdvp-og-2.4-002` | a.text | 直訳調 | 任意 | Pass the 50 closest records to the assistant instead of ten | アシスタントに渡す意味が最も近い記録を10件から50件に増やす | アシスタントに渡す、意味が最も近い記録を10件から50件に増やす |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |

英文についての申し送り（英文は直さない）：

- なし
