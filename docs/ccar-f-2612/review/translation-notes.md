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
