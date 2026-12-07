# CCAR-F レビュー：pilot（通し運転）

- レビューしたコミット：`content/ccar-f-pilot` の `cfc7f77`
- 日付：2026-12-08
- 回：1回目
- 手順：`docs/ccar-f/review/README.md`

## まとめ

| 問題ID | 判定 | 主な理由 |
|---|---|---|
| ccarf-og-1.2-001 | 合格 | 解く側は正解を選んだ。分類器の選択肢を「目標は満たせるが最初の一手としては大きい」と挙げたのは、計画どおりの読み方 |
| ccarf-og-1.2-002 | 合格 | 問いを「重複した検索の手間を減らす」に絞った変更は適切。1つにまとめる選択肢は、問題文の「時間を短くするため」で誤りと読めている |
| ccarf-og-1.2-003 | 合格 | |
| ccarf-og-1.3-001 | 合格 | 複数選ぶ問題。2つの症状と2つの正解の対応が明確 |
| ccarf-og-1.3-002 | 合格 | Codex が計画の `why_wrong` の不正確な点を `note` で正しく直していた（「計画への反映」） |
| ccarf-og-1.3-003 | 合格 | CLAUDE.md の選択肢は、範囲の違い（S10）で1つの理由として説明できている |

6問すべて合格です。直すことはありません。次は、ユーザーによる作風の確認（指示書の工程6）です。

## 確認の結果（6問共通）

| 確認 | 結果 |
|---|---|
| `./dev validate` | エラー0件 |
| `tools/check_ccar_f.py` | エラー0件、警告0件（公式サンプルとの言い回しの重なりも確認。S01 あり） |
| 長さ | 問題文 66〜74語、選択肢 19〜24語、1問の中の最長と最短の比は最大1.14。正解が最も長いのは1つ選ぶ5問のうち0問 |
| 正解を隠して解く | 6問すべて正解。確信度は 4・5・5・5・5・5 |
| 選択肢だけ | 6問すべて当たり（確信度はすべて4）。理由はすべて原則によるもの（「コーディネーターが依頼ごとに選ぶ」「重複をもとで防ぐ」など）で、長さや言い回しを挙げたものはない。下の「選択肢だけのテストについて」も参照 |

### 選択肢だけのテストについて

6問すべてが選択肢だけで当たったので、比べるために、試験ガイドの公式サンプル12問の選択肢だけを、同じ方法（選択肢を並べ替え、問題文を隠す）で解かせました。結果は **12問すべて当たり（確信度3〜5）** でした。

- 解く側の Claude は、問題文がなくても、選択肢からベストプラクティスを見分けられます。選択肢だけで当たることは、この試験では欠陥の証拠になりません。
- 一方、公式サンプルでは、理由として「最も長く詳しい」「誤答らしい書き方」を挙げたものが3問ありました。こちらの6問では、そうした理由はありませんでした。
- この結果を受けて、レビューの手順（`README.md` の「3」）の読み方を、「当てた理由が表面の手がかりのときだけ直す」に改めました。

## ccarf-og-1.2-001

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 4） | 分類器の選択肢を「目標は満たせるが、最初の一手としては費用と複雑さが大きい」として `also_defensible` に挙げた。`first-step` の問いの意図どおりの読み方で、正解が2つになっているわけではない |
| 資料との突き合わせ | OK | 正解：S01 1.2「analyze query requirements and dynamically select which subagents to invoke rather than always routing through the full pipeline」。S81「Scale effort to query complexity」（単純な事実調べは1エージェント、3〜10回のツール呼び出し） |
| 誤りの理由が1つ | OK | キャッシュ（繰り返しがまれ）、全段の並列化（依存関係）、分類器（最初の一手として大きい）。どれも問題文の条件で誤りと言える |
| 作風 | OK | |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.2-002

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 資料との突き合わせ | OK | 正解：S01 1.2「Partitioning research scope across subagents to minimize duplication (e.g., assigning distinct subtopics or source types to each agent)」。S81「Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries」 |
| 誤りの理由が1つ | OK | |
| 作風 | OK | 問いを「重複した検索の手間を最も効果的に減らす変更」に絞ったのは Codex の判断。1つにまとめる選択肢が「重複をなくす」点では最大になるおそれがあったが、問題文の「時間を短くするために並列で動かしている」で誤りと読めることを、解く側の理由で確かめた |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.2-003

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 資料との突き合わせ | OK | 正解：S01 1.2「iterative refinement loops where the coordinator evaluates synthesis output for gaps, re-delegates ... and re-invokes synthesis until coverage is sufficient」。直接のやりとりの誤り：S01 1.2「Routing all subagent communication through the coordinator for observability, consistent error handling, and controlled information flow」 |
| 誤りの理由が1つ | OK | |
| 作風 | OK | 公式サンプル Q7（分解が狭い）にならないよう、「計画したサブトピックはすべて割り当て済み」と書けている（`avoid` を守っている） |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.3-001

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 資料との突き合わせ | OK | 正解：S01 1.3「Including complete findings from prior agents directly in the subagent's prompt」「Using structured data formats to separate content from metadata (source URLs, document names, page numbers)」。知識の誤り（システムプロンプトで会話を読ませる）：S32 の表で、サブエージェントが受け取らないものに「The parent's conversation history or tool results」。知識の誤り（`memory: 'project'`）：S13「The `memory` field gives the subagent a persistent directory that survives across conversations」、S01 1.3「do not ... share memory between invocations」 |
| 誤りの理由が1つ | OK | |
| 作風 | OK | 問いに "Which TWO" がある |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.3-002

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 資料との突き合わせ | OK | 正解：S01 1.3「Spawning parallel subagents by emitting multiple Task tool calls in a single coordinator response rather than across separate turns」。S81（3〜5のサブエージェントを並列に起動）。知識の誤り（`maxTurns`）：S32 の `AgentDefinition` の表「Maximum number of agentic turns before the agent stops」。上限を下げても順番待ちは減らない |
| 誤りの理由が1つ | OK | 1つにまとめる選択肢の `note` は、計画の `why_wrong`（「1つのサブエージェントの中では順番に処理する」）を、「コーディネーターが検索と文書の分析を順番に扱うことは変わらない」に直してある。サブエージェントの中でもツールを並列に呼べる（S81）ので、Codex の直し方のほうが正確 |
| 作風 | OK | Task ツールの初出に現行の名前 `Agent` を併記（G-1.3-a）。`allowedTools` は出ていない（G-1.3-b） |

- 判定：合格
- 直すこと：なし

## ccarf-og-1.3-003

| 確認 | 結果 | メモ |
|---|---|---|
| 正解を隠して解く | 正解（確信度 5） | |
| 資料との突き合わせ | OK | 正解：S01 1.3「subagent context must be explicitly provided in the prompt」。知識の誤り（コーディネーターのシステムプロンプト）：S32 の表で、サブエージェントが受け取らないものに「The parent's system prompt」。知識の誤り（CLAUDE.md）：S10「Keep it to facts Claude should hold in every session」。依頼ごとに変わる条件を書く場所ではない |
| 誤りの理由が1つ | OK | Codex が作業メモで確認を求めた点。CLAUDE.md の選択肢は「届かない」ではなく「範囲が違う」で誤りと説明しており、S10 で裏付けられる。解く側も同じ理由（と、同時に動く依頼でぶつかること）で退けた |
| 作風 | OK | |

- 判定：合格
- 直すこと：なし
- 難しさ：計画では3（応用）。知識の誤りが2つあり、1.3-001 より判断が多いので、3のままとする。ただし、解く側の Claude には易しかった（確信度5）。難しさは、この手順では測れない（`README.md` の「3」）

## 計画への反映（本番の前に Claude が直す）

この回のレビューと、Codex の作業メモ（codex-006 の「通し運転のふりかえり」）から、本番の計画に反映することです。

1. **`why_wrong` の正確さ。** 1.3-002 の「1つにまとめる」の `why_wrong` は、サブエージェントの中でもツールを並列に呼べることと合っていなかった。計画を作るときに、`why_wrong` も資料と突き合わせる（判断の誤りでも、理由が事実に触れる場合）。
2. **`avoid` と `situation` の書き方。** 1.2-002 では、`situation` が「同じ依頼」と書く一方で、`avoid` が「同じだと露骨に書かない」と求めていて、Codex が迷った。問題文にどこまで出してよいかを、`situation` の中で具体的に書く。
3. **同じ TS の中で切り口を散らす。** 1.3-001 と 1.3-003 は、どちらも「サブエージェントへの文脈の受け渡し」を問うている。本番では1つの TS に7問作るので、計画の段階で切り口（症状と原則の組み合わせ）が重ならないようにする。
4. **確認ツールで足りなかった点。** Task ツールの初出に `Agent` を併記しているか（順番まで）、選択肢に `allowedTools` が出ていないかは、手で確かめていた。`tools/check_ccar_f.py` に足す。

## 作風の確認（ユーザー、2026-12-08）

- 指摘：選択肢ごとの理由（`note`）と解説（`explanation`）が長い。
- 比べた結果：1問の理由と解説の合計（英語の語数、中央値）は、CCDV-F 60、CCAR-P 96、公式サンプル約75に対して、この6問は150だった。
- 対応（ユーザーが承認）：作問ガイドの「4-4」を、正解の `note` 約20語・誤りの `note` 約15語・`explanation` 1文15〜25語、1問の合計80〜100語（4択）に改めた。`tools/check_ccar_f.py` は上限を超えると警告する。
- Codex が6問の `note` と `explanation` だけを短くする（`docs/tasks/codex-007-shorten-ccar-f-pilot-feedback.md`）。終わったら、変えた部分だけをもう一度レビューする（2回目）。
- 作風の確認は、1問目（1.2-001）までで中断している。短くしたあとに、2問目から続ける。

## 2回目（2026-12-08）：理由と解説を短くしたもの

- レビューしたコミット：`content/ccar-f-pilot` の `3517bdd`（codex-007）
- 範囲：変えた `note` と `explanation` だけ（問題文・選択肢・正解は1回目で合格）

| 確認 | 結果 |
|---|---|
| 変えたところ | 6問とも、`en.options[].note` と `en.explanation` 以外は1回目（`cfc7f77`）と同じ |
| `./dev validate` | エラー0件 |
| `tools/check_ccar_f.py` | エラー0件、警告0件（長さの警告も0件） |
| 長さ | 1問の理由と解説の合計は 87・91・89・111（5択）・88・95語。1回目の142〜184語から約4割短くなった |
| 中身 | 1回目にレビューした理由から外れていない。1.3-002 の「1つにまとめる」は「コーディネーターが検索と文書の分析を順番に扱う」、1.3-003 の CLAUDE.md は「範囲が違う」の趣旨を保っている。資料と食い違う主張は足されていない |

| 問題ID | 判定 |
|---|---|
| ccarf-og-1.2-001 | 合格 |
| ccarf-og-1.2-002 | 合格 |
| ccarf-og-1.2-003 | 合格 |
| ccarf-og-1.3-001 | 合格 |
| ccarf-og-1.3-002 | 合格 |
| ccarf-og-1.3-003 | 合格 |

作風の確認は、2問目（1.2-002）から続ける。

## 難しさの確認（2026-12-08）

ユーザーから、「全体に易しい。ウェブでは CCAR-F は CCAR-P より難しいという記事が多い」という指摘があった。
比べる相手は、試験ガイドの公式サンプル12問だけにした（ガイドが、サンプルで形式と難しさを示すと書いているため）。

### 弱いモデルに解かせる

正解を隠した問題用紙（シナリオの説明つき、選択肢は並べ替え）を、Haiku に3回ずつ解かせた。

| | 公式サンプル12問 | 通し運転の6問 |
|---|---|---|
| 正解（3回） | 12/12・12/12・12/12 | 6/6・6/6・6/6 |
| 確信度の平均 | 約4.58 | 約4.61 |
| ほかの選択肢も正解と言えるとした割合 | 33%（36回中12回） | 28%（18回中5回） |

- 差はない。ただし、Haiku でも公式サンプルを全問正解するので、この方法では難しさの違いを測れない。
- 6問で挙げられたのは、1.2-001 の分類器（3回）と、1.2-002 の「1つにまとめる」「訪問済み URL の共有」（各1回）。どれも問題文の条件で誤りと言えるので、直さない。

### 作りを比べる

公式サンプルを、解くときに必要な判断で4つの型に分けた。

| 型 | 公式サンプル | 通し運転の6問 |
|---|---|---|
| `direct`（直すところがそのまま読める） | S2、S5、S7、S8 | 6問すべて |
| `symptom`（症状から原因を推理する） | S1、S3、S12 | 0問 |
| `tradeoff`（筋の通る選択肢を条件で選び分ける） | S6、S9、S11 | 0問 |
| `knowledge`（正確な名前・置き場所・フラグが要る） | S4、S10 | 0問 |

- 6問が易しく感じられるのは、1問ずつの欠陥ではなく、型が `direct` に偏っているため。
- `knowledge` のサンプル（S4、S10）は、どちらも Claude Code のシナリオ。マルチエージェントのシナリオ（S7〜S9）にはない。

### 対応（ユーザーが承認）

- 作問ガイドに「3-1. 問題の型」を足した。計画の1問ごとに `pattern` を1つ決め、180問の配分をサンプルに合わせる（`direct` 約60、`symptom` 約45、`tradeoff` 約45、`knowledge` 約30。`plan/targets.json` の `patterns`）。
- 1問に使う型は1つだけにする（重ねると本番より難しくなるため）。
- 検討したが採用しなかったもの：誤りの選択肢を消すためだけの一文を問題文に書かない、という決まり。サンプルも条件で選択肢を絞っており、なくすと正解が2つに読めるおそれがあるため。
- `tools/check_ccar_f.py` は、`pattern` の値を確かめ、型ごとの数を集計し、目安を超えると警告する。
- 通し運転の6問は、どれも `direct` として計画に記録した。作り直さない。
