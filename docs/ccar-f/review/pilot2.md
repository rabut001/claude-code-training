# CCAR-F レビュー：pilot2（試作2：新しい3つの型）

- レビューしたコミット：`content/ccar-f-pilot2` の `87db589`
- 日付：2026-12-08
- 回：1回目
- 指示書：`docs/tasks/codex-008-author-ccar-f-pilot2.md`

## まとめ

| 問題ID | 型 | 判定 | 主な理由 |
|---|---|---|---|
| ccarf-og-1.2-004 | `symptom` | 合格 | 問題文は症状（欠落の割合、終わる順番、記録の欠け、エラーの扱いのばらつき）だけで、原因を書いていない |
| ccarf-og-1.3-004 | `symptom` | 合格 | `description` の中身を出さず、「選ばれれば役目は果たせる」という観察から、選ぶときの情報を疑わせる |
| ccarf-og-1.2-005 | `tradeoff` | 合格 | 時期で分ける・1つにまとめる、がどちらも一般には筋が通り、80%と24分/10分で決まる |
| ccarf-og-1.3-005 | `tradeoff` | 合格 | 一覧を広げる・もう一度検索する、が筋の通る対案で、「足りない資料が話題ごとに違う」と15分で決まる |
| ccarf-og-3.1-001 | `knowledge` | 合格 | `@` の取り込みと、存在しない `include:` を見分ける正確な知識が要る |
| ccarf-og-3.2-001 | `knowledge` | 合格 | `context: fork` と、`disable-model-invocation`・存在しない `output`・`/compact` の役目の違いを知っている必要がある |

## 確認の結果（6問共通）

| 確認 | 結果 |
|---|---|
| 機械的な確認 | `validate` OK。`check_ccar_f.py` はエラー0件・警告0件（S01 があるので、公式サンプルとの言い回しの重なりも確かめた） |
| 長さ | 問題文 54〜77語。選択肢は1問の中で19〜25語にそろい、正解だけが長い問題はない。理由と解説の合計は 91〜97語（目安 80〜100語） |
| 正解を隠して解く | 6問とも正解。確信度は 5 が5問、4 が1問（1.3-005）。ほかにも正解と言える選択肢（`also_defensible`）は0件 |
| 選択肢だけ | 6問とも当たり（確信度 4〜5）。理由はどれも原則（「コーディネーターが順番とエラーを扱う」「`description` で選ばれる」「`include:` は存在しない」など）で、長さや言い回しではない |
| 計画との対応 | 正解・誤りの選択肢・`avoid` は計画どおり。1.3-004 に `allowedTools`、3.1・3.2 に `/memory`・`/context`・`allowed-tools`・`argument-hint`・`paths` は出てこない |
| 和訳 | 6問とも `ja` は `todo`。`supplement` はない |

- 選択肢だけで当たったことは、欠陥の証拠になりません（`README.md` の「3」）。公式サンプル12問も同じ方法で全問当たっています。
- 正解を隠したテストでは、**型を変えて難しくなったかどうかは測れません**（解く側も Claude で、公式サンプルでも上限に達する）。難しさは、ユーザーの作風の確認で見てもらいます。

## ccarf-og-1.2-004

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | 「順番とエラーの扱いを1か所で決められる」という理由で選んだ |
| 選択肢だけ | 当たり（確信度 4） | 理由は「ハブ＆スポークでは、コーディネーターが経路とエラーを扱う」 |
| 資料との突き合わせ | OK | 正解：S01 の 1.2「Routing all subagent communication through the coordinator for observability, consistent error handling, and controlled information flow」 |
| 誤りの理由が1つ | OK | a は指示で順番を強制できない。c は追えるようになるだけで、順番を決めない。d は役目を広げるだけ |
| 型（`symptom`） | OK | 問題文は「サブエージェント同士が直接渡している」とは言わず、記録の欠けと、検索がエラーを再試行することから推理させる。原因の言葉（サブエージェント同士のやりとり）は誤りの選択肢 c にだけ出る |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.3-004

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | 「`prompt` は選ばれたあとに効く。選ぶのは `description`」と、知識の誤り a を正しく退けた |
| 選択肢だけ | 当たり（確信度 5） | 理由は「`AgentDefinition` の `description` で選ばれる」 |
| 資料との突き合わせ | OK | 正解：S32「Claude automatically decides when to invoke subagents based on the task and each subagent's `description`」。誤り a（knowledge）：S32 の表で `prompt` は「The agent's system prompt defining its role and behavior」、`description` は「Natural language description of when to use this agent」 |
| 誤りの理由が1つ | OK | a は選ぶときの情報を変えない。b は検索の役目のままでページ番号つきの抜き出しにならない。d は同じ説明のまま |
| 型（`symptom`） | OK | `description` の中身や名前を問題文に出していない。「選ばれれば役目を果たす」で、実行側の問題ではないことだけを示している |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.2-005

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | c（時期で分ける）を「どの担当も3種類を検索するので、報道が多くなる」、d を「24分かかる」で退けた |
| 選択肢だけ | 当たり（確信度 4） | 理由は「範囲が重ならない分け方」。原則による |
| 資料との突き合わせ | OK | 正解：S01 の 1.2「Partitioning research scope across subagents to minimize duplication (e.g., assigning distinct subtopics or source types to each agent)」。S81「Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries」 |
| 誤りの理由が1つ | OK | b は報道の偏りが残る。c は24分で10分を超える。d は数の多い報道を選ぶ |
| 型（`tradeoff`） | OK | 時期で分ける（S01 の「subtopics」に当たる一般的な分け方）と、狭いテーマを1つにまとめる（S81 の規模の合わせ方）が、どちらも一般には筋が通る。決め手の80%・24分・10分は、試験運用の事実として書かれ、「この選択肢を消すための一文」に見えない |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.3-005

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 4） | ほかの3つを「手順が固いまま」「時間を超えるおそれ」「あいまいな指示」で退けた |
| 選択肢だけ | 当たり（確信度 4） | 理由は「決まった手順ではなく、目的・範囲・品質の基準を渡す」 |
| 資料との突き合わせ | OK | 正解：S81「Our prompting strategy focuses on instilling good heuristics rather than rigid rules」と、同じ段落の「adjusting search approaches based on new information」 |
| 誤りの理由が1つ | OK | a は今回の例には効くが、話題ごとに違う不足に追いつかない。b は時間を超えるおそれ。c は基準のない「よく探して」 |
| 型（`tradeoff`） | OK | 一覧を広げる、見つからないときにもう一度検索する、は一般には筋が通る。「足りない資料は話題ごとに違う」と15分で決まる |

- 判定：合格
- 直すこと：なし
- Codex の申し送り（9分は実行全体の時間なので、検索をもう一度しても18分になるとは言えない）は正しい読み方です。Codex は数値を変えず、b の理由を「15分を超えるおそれ」にしました。解く側は b をほかにも正解と言える選択肢に挙げておらず、正解は1つに決まっています。ただ、時間だけで b を消すには弱いので、計画の書き方の教訓にします（下の「計画への反映」）。

## ccarf-og-3.1-001

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 選択肢だけ | 当たり（確信度 4） | 理由は「`@path` の取り込みは実在し、取り込むファイルからの相対パスになる。`include:` は存在しない」 |
| 資料との突き合わせ | OK | 正解：S10「CLAUDE.md files can import additional files using `@path/to/import` syntax」「Relative paths resolve relative to the file containing the import, not the working directory」。誤り a（knowledge、nonexistent-feature）：S10 に CLAUDE.md のフロントマターの項目はない（まとめ資料 `d3.md` の 3.1）。誤り c（wrong-scope）：S10 で `~/.claude/CLAUDE.md` はユーザー自身の設定 |
| 誤りの理由が1つ | OK | a は存在しない。c は共有されない。d は1つの写しという条件に反する |
| 型（`knowledge`） | OK | 問題文に `@` も取り込みという言葉も出さず、正解に構文の知識が要る |

- 判定：合格
- 直すこと：なし

## ccarf-og-3.2-001

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 選択肢だけ | 当たり（確信度 5） | 理由は「`context: fork` は別のサブエージェントで動く。`output: summary` は存在しない」 |
| 資料との突き合わせ | OK | 正解：S11「Add `context: fork` to your frontmatter when you want a skill to run in isolation」「The subagent doesn't see your conversation history, so the skill's instructions have to stand on their own」「its result arrives in your conversation when it completes」。誤り a（knowledge、wrong-mechanism）：S11 の表で `disable-model-invocation` は「prevent Claude from automatically loading this skill」。誤り b（knowledge、nonexistent-feature）：S11 のフロントマターの表に `output` はなく、「Claude Code ignores a field it doesn't recognize without reporting an error」。誤り d：S12「`/compact` summarizes it to free space」（会話全体をまとめる） |
| 誤りの理由が1つ | OK | |
| 型（`knowledge`） | OK | 問題文に `context: fork` もサブエージェントという言葉も出さない。「会話の履歴が要らない手順」で、fork の条件（指示が単独で成り立つ）を満たすことを示している |

- 判定：合格
- 直すこと：なし
- 正解の `note` の「returns a summary」は、資料では「its result arrives in your conversation」です。監査の結果を返すという意味で食い違いはないので、直しません。

## 計画への反映（本番の前に Claude が直す）

- **時間の上限で選択肢を消すときは、繰り返す部分の時間を状況に書く。** 1.3-005 では「実行全体で約9分」としか書いておらず、検索をもう一度したときに15分を超えるとは言い切れなかった（Codex の申し送り）。例：「そのうち検索が約7分」。
- 型の書き方は、作問ガイドの「3-1」だけで伝わった。Codex は6問とも計画を変えずに型どおりに書け、作業メモの「分かりにくかったところ」も、`symptom` と `knowledge` の境目を「問題文で何を判断させるか」で読んだ、という1点だけだった。この読み方で正しい（1.3-004 は症状から選ぶ仕組みを疑わせるのが主で、`prompt` との違いの知識は誤りの選択肢を退けるのに使う）。

## 次の確認

- ユーザーの作風と難しさの確認：6問とも見てもらう（試作なので）。特に、通し運転の `direct` の6問と比べて、本番に近い難しさになったか。
