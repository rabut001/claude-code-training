# Claude Certified Architect – Foundations（`ccar-f-2612`）：和訳の申し送り

書くのは Claude。訳す役（Codex）と、和訳の確認役が読む。どの試験でも効く決まりは、ここに書かず `docs/translation-guide.md` に上げる。

## 1. この試験の特徴

- 訳すのは、足した問題と直した問題だけ。残した165問は、旧版の和訳をそのまま使う。**同じスキルの残した問題と、訳語をそろえる**（*root `CLAUDE.md`* は「ルートの `CLAUDE.md`」、*session* は「セッション」、*job* は「ジョブ」、*conventions* は「規約」）。
- 選択肢は、「やること」を動詞で始めた文。代償や理由の決まった結びはない。文末の形を4つでそろえる。
- 問いの文（*What change would most effectively address this?*）は、比べる基準（最も効果的に、最も適切に）を落とさない。
- 問う仕組みの説明（フックがいつ動くか、フラグが何を置き換えるか、など）を、問題文と選択肢の訳で補わない。サンプルも、仕組みを説明しない。
- 問題文の "you"・"your team" は「あなたの」と訳さず、「チームは」などの自然な主語にするか、省く。

## 2. 問題ごとの訳し方

| 問題ID | 英語 | 訳し方 | 決めた人・日付 |
|---|---|---|---|
| ccarf2612-og-3.1-008 | two rules / allow rule / preference / fires | チームの2つの *rules* は「決まり」（`.claude/rules/` のルールや、権限のルールと混ぜない）／「許可（allow）ルール」／「好み」でなく「（小さい関数を）推奨する」など、例外を認めることが分かる形／フックが「動く」。許可ルールでは生成ツールが動かない、とは選択肢で言わない | Claude・2026-12-27 |
| ccarf2612-og-3.3-004 | rule file / load automatically wherever it applies / Accept it・Reject it / not for one part of it | 「ルールファイル」／規約が当てはまる所ではどこでも「自動的に読み込まれる」／提案を「採用する」「採用しない」で4つの書き出しをそろえる／コードの「一部のため」ではなく、すべてのコードのため。`src/**/*` がほかの2つのフォルダに合わないことは、問題文の訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-1.1-005 | a message with the role `tool` / a text block / leave … unset / note the gap | 「`tool` というロールのメッセージ」／「テキストブロック」（`tool_result` と対比）／「設定しない」（*false* にする、ではない）／抜けている文書があることを「調査結果に明記する」 | Claude・2026-12-27 |
| ccarf2612-og-1.3-001 | synthesis / invoke / 'the research so far' / the coordinator's conversation | 「情報統合」（用語集と、同じ試験の残した問題のとおり。サブエージェントの名前）／「呼び出す」／「これまでの調査」と引用のまま／コーディネーターの会話履歴が渡っていないことを、訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-1.4-007 | verified / check / completes / reminder | 「本人確認済み」でなく「確認済み」（*verified* の欄の話）／足りない「仕組み」を完成させる追加はどれか、と問う／*unless* の条件（一致しない限り拒否）を逆にしない | Claude・2026-12-27 |
| ccarf2612-og-1.5-005 | amounts / whole cents / quote / Which hook | 「金額」／「セント単位の整数」／客に「伝える」（引用ではない）／4つの選択肢は、どれもフックの名前と対象を同じ調子で訳す。フックがいつ動くかを、問題文と選択肢で補わない | Claude・2026-12-27 |
| ccarf2612-og-1.6-007 | open-ended sessions / always requires the same six steps / a set sequence / legacy subsystems | 「手順を決めないセッション」など、Claude が手順を決めることと合う形／作業に必ず要る手順で、実際に踏んだ手順ではない／「決まった順序」／「レガシーのサブシステム」 | Claude・2026-12-27 |
| ccarf2612-og-1.7-006 | conclusions / rests on / settled findings / mark … to be checked again | 「結論」でそろえる／「根拠となるファイル」／「確定した調査結果」／「再確認の対象として印を付ける」。どちらの結論が古いかを、問題文の訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-3.1-007 | deny rule / Deny the job all file edits / contract | 「拒否（deny）ルール」／ジョブに「ファイルの編集を一切許可しない」（ルールの名前ではない動詞）／「API の契約ファイル」（法律の契約ではない） | Claude・2026-12-27 |
| ccarf2612-og-3.6-007 | round / by themselves / decide in advance | 修正と再実行の「1回分」／人の手を借りずに「自然に」終わる／実行の前に「あらかじめ決めておく」 | Claude・2026-12-27 |
| ccarf2612-og-3.6-008 | rules / handles its tools badly / instead of | 6つの *rules* は「決まり」（3.1-008 と同じ）／「ツールをうまく使えなくなった」／置き換わったことが原因だとは、問題文の訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-3.6-009 | Code Review, the managed service / reviews / skip | 製品名の「Code Review（マネージドサービス）」と、ふつうの「レビュー」を分ける／「対象から外す」。選択肢 d の *skill* は「スキル」 | Claude・2026-12-27 |
| ccarf2612-og-2.1-009 | runs / broke / the start / code search | テストの「実行」（記録の1件ずつ。テストの「実行結果」でもよいが、4つの選択肢でそろえる）／テストが「失敗し始めた」（*began to fail* と同じこと）／失敗の「始まり」／「コード検索」。説明に範囲が書かれていない、とは問題文の訳で言わない。ツールの説明の英文（バッククォートの中）は訳さず、そのまま残す | Claude・2026-12-27 |
| ccarf2612-og-2.2-003 | rejects / handler throws / malformed / stack trace | アカウントサービスが要求を「拒否する」／「ハンドラーが例外をスローする」／アドレスの「形式が正しくない」／「スタックトレース」。メールアドレスが実在しない、とは言わない | Claude・2026-12-27 |
| ccarf2612-og-2.4-001 | existing / commit / entry / forbids | 「既存の」GitHub MCP サーバー／リポジトリに「コミットする」／`.mcp.json` の「エントリ」／会社の規定で「禁止」。*every run* は、技術者の実行と CI の実行の両方 | Claude・2026-12-27 |
| ccarf2612-og-4.1-005 | finding / act on / on purpose | レビューの「指摘」（調査結果ではない）／コメントに「対応する」／「意図的に」。報告するものはもうプロンプトにある、という関係を崩さない | Claude・2026-12-27 |
| ccarf2612-og-4.4-004 | retry / hold / check / For which of these failures | 「再試行」／欄に値が「入っている」／コードの「チェック」（同じ試験の 4.4-003 と同じ）／問いは「再試行が最も効果的なのは、どの失敗か」。値が契約書のどこにあるかを、選択肢の訳で補わない | Claude・2026-12-27 |
| ccarf2612-og-4.6-007 | run / keep theirs / reading | `claude -p` の「実行」（1回の実行がコードとテストを書いた）／既存の予定は「元のタイムゾーンのまま」／チケットの「解釈」（*misreading* は「読み違い」）。実行が読み違えた、とは問題文の訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-5.1-004 | block / section header / synthesis / position | 入力の「ブロック」／「節の見出し」／「情報統合」／入力の中の「位置」。真ん中だから落ちる、とは問題文と選択肢の訳で説明しない | Claude・2026-12-27 |
| ccarf2612-og-5.1-006 | chat component / act against / what the customer asked for / request | 「チャットのコンポーネント」／顧客が頼んだことに「反する対応をする」／顧客が「頼んだこと」（返金の「請求」ではない）。API の *request* は「リクエスト」、顧客の *request* は「依頼」と訳し分ける／はじめのメッセージが送られなくなった、とは問題文の訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-5.1-007 | screening step / tool definitions / cut / scope | 「選別ステップ」／「ツール定義」／文書の末尾を「切り捨てる」／サブトピックの「範囲」。定義が入力を占めている、とは問題文の訳で言わない | Claude・2026-12-27 |
| ccarf2612-og-5.6-004 | contested / settled / wording / agreed | 「異論のある」（旧版の訳と同じ）／「確定した」値／a の *wording* は、出典がその値をどう述べているか（「表現」）。書き方を整えることではない／「一致している」調査結果 | Claude・2026-12-27 |
