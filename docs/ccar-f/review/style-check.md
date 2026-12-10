# CCAR-F 作風の確認の記録

ユーザーが見た結果を、見た順に1行ずつ足します。進め方は `docs/tasks/claude-002-ccar-f-style-check.md` にあります。
`verdicts.json` の `user` への反映は、メインのセッションが行います（反映したら「反映」の列に印を付けます）。

| 日付 | 問題ID | バッチ | 結果（ok / ng） | ユーザーの指摘（ng のとき、どこをどう直すか） | 反映 |
|---|---|---|---|---|---|
| 2026-12-08 | ccarf-og-2.1-003 | b07 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-2.3-007 | b09 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.4-001 | b03 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.4-004 | b03 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.4-007 | b03 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.7-003 | b06 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.5-005 | b04 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.5-006 | b04 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.6-004 | b05 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.7-004 | b06 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-2.1-006 | b07 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-2.4-006 | b10 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-2.5-004 | b11 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.2-006 | b01 | ok | | 2026-12-09 |
| 2026-12-08 | ccarf-og-1.2-007 | b01 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.3-006 | b01 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.3-007 | b01 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-001 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-002 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-003 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-004 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-005 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-006 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.1-007 | b02 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.2-001 | b08 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.2-005 | b08 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.4-003 | b03 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.5-003 | b04 | ng | 問題文の "several seconds earlier than their logged blocks" の「数秒」をやめる。`PostToolUse` は結果が返った直後に動き、発動までに数秒かかるわけではないので、「直後」などの表現にする（例：返金が完了した直後にブロックが記録された、と読める形）。ほかはこのままでよい | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.6-003 | b05 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-1.7-002 | b06 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.1-001 | b07 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.2-004 | b08 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.3-001 | b09 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.4-005 | b10 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-2.5-002 | b11 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.1-002 | b12 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.1-005 | b12 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.2-006 | b13 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.3-002 | b14 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.4-006 | b15 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.5-005 | b16 | ok | | 2026-12-09 |
| 2026-12-09 | ccarf-og-3.6-002 | b17 | ok | | 2026-12-09 |
| 2026-12-10 | ccarf-og-1.5-003 | b04 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.1-002 | b18 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.2-004 | b19 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.3-006 | b20 | ng | 問題文の1文目で、請求書から項目を取り出しているのが Claude（LLM）だと明記する（例：`Claude extracts only `invoice_date`, `amount`, and `currency` from each invoice; every record passes schema validation.`、88語）。いまの "The invoice path extracts" では、読み取りが LLM の作業だとわからず、ツールやスクリプトで対応する案（b）のほうが妥当に見える。LLM の作業だと明確になれば、ほかはこのままでよい | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.4-001 | b21 | ng | 問題文の "A sample spans many constructs; varying messages prevent grouping category/message/outcome records by trigger." を "Sampled dismissals span many constructs, and varying messages prevent grouping them by what triggered them." に差し替える（語数は同じ15語）。記録の項目（category、message、outcome）は、ほかの文から読み取れるので並べなくてよい。ほかはこのままでよい | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.4-002 | b21 | ng | 問題文が電報のように詰まっていて読みにくい（"a script requires PR files and changed-hunk lines"、"6% fail: ... versus ..."、"The goal: ..."）。どの選択肢の決め手にもならない「プロンプトでもう指示している」と、目標の文（「ほとんどが本物の問題」から読み取れる）を削り、残りを普通の文にする。次の案のように書き直す（91語）："The review step runs `claude -p` with the team's review prompt and returns structured findings (file, line, severity, message) that the pipeline's script posts as inline comments. Before posting, the script rejects findings whose line is outside the pull request's changed hunks. About 6% are rejected, such as line 212 of `src/auth/session.py`, whose changes span lines 40–75. Most describe real problems but cite the wrong line, sometimes in another hunk. Rerunning the whole review gave similar rejection rates. What should the team do with the rejected findings?" 選択肢・note・解説はこのままでよい | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.5-002 | b22 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.6-006 | b23 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.1-003 | b24 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.2-003 | b25 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.3-003 | b26 | ng | 立て直せる見込みが問題文に示されていないので、a（失敗の情報を渡して立て直すか、抜けを記録して進む）と b（見つからなかったとして進む）のどちらが妥当か決めにくく、b のほうが余計な処理がなくて妥当に見える。同じ情報源へのやり直しの成功率は書かず（d が正解に近づき、「ずっとつながらない」と食い違うため）、別の情報源で補えることが多いと示す。案："In 15% of runs, one source stays unreachable for the remaining run, though other sources often cover its topic. The other tasks succeed, but users get no report."（87語から95語）。ほかはこのままでよい | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.4-003 | b27 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.5-004 | b28 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.6-003 | b29 | ok | | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.3-006 | b20 | ok | 直したあとの文面（codex-047）を確認 | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.4-001 | b21 | ok | 直したあとの文面（codex-047）を確認 | 2026-12-10 |
| 2026-12-10 | ccarf-og-4.4-002 | b21 | ok | 直したあとの文面（codex-047）を確認 | 2026-12-10 |
| 2026-12-10 | ccarf-og-5.3-003 | b26 | ok | 直したあとの文面（codex-047）を確認 | 2026-12-10 |
