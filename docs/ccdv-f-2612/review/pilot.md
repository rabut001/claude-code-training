# CCDV-F 2612 レビュー：pilot（試作）

- レビューしたコミット：`content/ccdv-f-2612-author` の `18d31d2`（指示書 `codex-050-ccdv-f-2612-pilot.md`）
- 日付：2026-12-11
- 回：1回目
- 手順：CCAR-F の `docs/ccar-f/review/README.md`（`check_ccar_f.py` は `--exam ccdv-f-2612` を付けた）

## まとめ

| 問題ID | 判定 | 主な理由 |
|---|---|---|
| ccdvf2612-og-2.1-001 | 合格 | |
| ccdvf2612-og-2.1-002 | 合格 | |
| ccdvf2612-og-2.1-003 | 合格 | |
| ccdvf2612-og-2.4-001 | 直す | 1分あたりのリクエスト数の上限が問題文になく、「上限を上げてもらう」も正解と読める（計画の欠陥。計画を直した） |
| ccdvf2612-og-2.4-002 | 合格 | |
| ccdvf2612-og-2.4-003 | 合格 | |

- 機械的な確認：`./dev validate` と `check_ccar_f.py --exam ccdv-f-2612` はエラー0件・警告0件（今の版のサンプル問題との言い回しの重なりも含む）。
- 正解を隠して解く：6問とも正解（確信度 4〜5）。ほかの候補を挙げたのは 2.4-001 だけ。
- 選択肢だけ：6問とも当たり（確信度 4〜5）。当てた理由はどれも原則（`tool_result` を必ず返す、`custom_id` で突き合わせる、拒否は HTTP 200、など）で、長さや言い回しではない。手順の「3」のとおり、これだけでは欠陥としない。

### 計画への申し送り（量産の前に）

- **選択肢だけで6問とも当たった。** CCAR-F の b12〜b14 と同じ傾向で、正解が教科書どおりのやり方のままだと、誤りの選択肢を問題文の事実で誤りにしても、選択肢だけで当てられる。量産の計画では、`docs/ccar-f/plan/README.md` の確認（バッチの半分以上で、正誤を問題文の事実で決める。1〜2問では、問題文がなければいちばんよく見える選択肢を、問題文の事実で誤りにする）を、はじめから当てはめる。今回の6問は、試作の目的（作風が伝わるか）は果たしているので、このまま合格にする。
- **誤りを数値で退けるときは、比べる相手の数値も書く。** 2.4-001 では、トークンの上限との比較はあったが、リクエスト数の上限がなかった。Codex も同じ点を申し送っていた。

## ccdvf2612-og-2.1-001

| 確認 | 結果 | メモ |
|---|---|---|
| 機械的な確認 | OK | |
| 正解を隠して解く | 正解（確信度 5） | 他の候補なし |
| 選択肢だけ | 当たり（確信度 5） | 理由は原則（すべての `tool_use` に `tool_result`） |
| 資料との突き合わせ | OK | 正解：S73「Add a `user` message with one `tool_result` block for each `tool_use` block in that content, even if the tool failed.」。誤り a（knowledge）：S73 の手順2「add the response's `content` unchanged as an `assistant` message」 |
| 誤りの理由が1つ | OK | c は「失敗した呼び出しの結果がないまま」、d は「数分止まる」 |
| 作風 | OK | 問題文 76語、選択肢 22〜27語。direct として、送っている内容が見える |

- 判定：合格
- 直すこと：なし
- Codex の申し送り（待てる時間の上限がない）：問題文の「several minutes」と、選択肢 d の「until the registry responds」で退けられる。数値を足す必要はない。

## ccdvf2612-og-2.1-002

| 確認 | 結果 | メモ |
|---|---|---|
| 機械的な確認 | OK | |
| 正解を隠して解く | 正解（確信度 5） | 他の候補なし |
| 選択肢だけ | 当たり（確信度 5） | 理由は原則（結果の順番は保証されない） |
| 資料との突き合わせ | OK | 正解・誤り a：S61「Batch results can be returned in any order, and might not match the ordering of requests」。誤り c（knowledge、`request_index`）：S61 の結果の行は `custom_id` と `result` だけで、`request_index` はガイドにも S61 にもない |
| 誤りの理由が1つ | OK | b は「予算に必要な割引を失う」（問題文の条件） |
| 作風 | OK | knowledge として、正解に `custom_id` の役目の知識が要る |

- 判定：合格
- 直すこと：なし

## ccdvf2612-og-2.1-003

| 確認 | 結果 | メモ |
|---|---|---|
| 機械的な確認 | OK | |
| 正解を隠して解く | 正解（確信度 5） | 他の候補なし。70%×半額＝35% の計算も解く側がした |
| 選択肢だけ | 当たり（確信度 4） | 理由は「ダイジェストは待てる、要約は待てない」。選択肢の "realtime" から推測している |
| 資料との突き合わせ | OK | 正解：S61「All usage is charged at 50 percent of the standard API prices」「after 24 hours」 |
| 誤りの理由が1つ | OK | b は待つ人、c はモデルを変えない条件、d はキャッシュできる部分の少なさ |
| 作風 | OK | tradeoff として、b・c・d は一般には正しいやり方 |

- 判定：合格
- 直すこと：なし
- Codex の申し送り（共有の指示の割合が数値でない）：「short shared instruction」で十分に退けられる。解く側も迷っていない。

## ccdvf2612-og-2.4-001

| 確認 | 結果 | メモ |
|---|---|---|
| 機械的な確認 | OK | |
| 正解を隠して解く | 正解（確信度 4） | **他の候補 b**：「1分あたりのリクエスト数の上限が書かれていない。1,200 がそれを超えていれば、上限を上げることも必要」 |
| 選択肢だけ | 当たり（確信度 4） | 理由は原則（徐々に増やし、`retry-after` を待つ） |
| 資料との突き合わせ | OK | 正解：S57 の Ramp limits「Start scheduled or bulk jobs at a low rate and spread requests evenly」「Wait at least the number of seconds in the `retry-after` header」。誤り c（knowledge）：S57「Limits are set at the organization level」 |
| 誤りの理由が1つ | **NG** | b を退ける事実がトークンの上限だけで、リクエスト数の上限との比較がない |
| 作風 | OK | symptom として、原因（ramp、burst、エラーコード）を書いていない |

- 判定：直す
- 原因：計画の `situation` に、リクエスト数の上限がなかった（計画の欠陥）。Claude が計画を直した（`situation` と、誤り「上限を上げてもらう」の `why_wrong`）。
- 直すこと：
  - 問題文の最後の観察（Console の使用量）を、直した計画の `situation` のとおりにする。その組織のそのモデルの上限が **1分あたり 4,000 リクエスト**であることを数値で書き、入力と出力のトークンも上限を大きく下回っていることを、続けて書く。
  - 誤りの選択肢「Request a higher rate limit tier ...」の `note` を、リクエスト数とトークンの両方が上限を下回っていることを理由にする形に直す（計画の `why_wrong`）。
  - そのほかの選択肢、正解、`explanation` は変えない。
  - 問題文はいま95語あり、上限の数値を足すと100語を超えやすい。ほかの部分の言い回しを短くして、100語以内に収める。数値（20,000、64、30→1,200、38%、20〜40秒、2回、4,000）は残す。

## ccdvf2612-og-2.4-002

| 確認 | 結果 | メモ |
|---|---|---|
| 機械的な確認 | OK | |
| 正解を隠して解く | 正解（確信度 5） | 他の候補なし |
| 選択肢だけ | 当たり（確信度 4） | 理由は原則（拒否は HTTP 200 で返る） |
| 資料との突き合わせ | OK | 正解：S03「A refusal is a successful HTTP 200 response with `stop_reason: "refusal"`」「Re-sending a refused request to the same model usually earns another refusal」。誤り d（knowledge）：同じ |
| 誤りの理由が1つ | OK | c は 30／4,000 トークンで退けられる |
| 作風 | OK | symptom として、`stop_reason`・refusal を問題文に書いていない |

- 判定：合格
- 直すこと：なし
- メモ：正しい選択肢だけが `stop_reason` と `refusal` を名指ししている。CCAR-F の b08 で見つかった「試験ガイドの用語が正解だけに出る」形に近い。ただ、問題文の HTTP 200 と30トークンで原因が絞れるので、今回は直さない。量産の計画では、誤りの選択肢にも同じ用語を使うようにする。
- Codex の申し送り（G-2.4-b と計画の `avoid` の両立）：計画のとおりでよい。G-2.4-b の「エラーか拒否かを書く」は、どちらかを問題文で決められるようにするという意味で、HTTP 200 という観察で満たしている。

## ccdvf2612-og-2.4-003

| 確認 | 結果 | メモ |
|---|---|---|
| 機械的な確認 | OK | |
| 正解を隠して解く | 正解（確信度 4） | 他の候補なし。b を退けた理由の一部（「PDF が動くのでベータのヘッダーはすでにある」）は解く側の誤った推測だが、もう一つの理由（ヘッダーで対応する形式は変わらない）で退けている |
| 選択肢だけ | 当たり（確信度 4） | 理由は原則（document ブロックは PDF とプレーンテキスト） |
| 資料との突き合わせ | OK | 正解：S54「For file types that the `document` block doesn't support (for example, .docx and .xlsx), convert the files to plain text and include the content directly in your message」。誤り a（knowledge）：S54 のエラーの一覧（見つからないファイルは 404、形式が合わないと 400 Invalid file type）。誤り b（knowledge）：S54「requests that send it keep working and keep returning the beta response shapes」。G-2.4-c の方針（ヘッダーを正解にしない）を守っている |
| 誤りの理由が1つ | OK | |
| 作風 | OK | knowledge として、対応する形式の知識が要る |

- 判定：合格
- 直すこと：なし
