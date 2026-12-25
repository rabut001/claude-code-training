# 取り込んだ問題の出典

共通の取り決めです（変えるには、ユーザーの承認が要ります。`AGENTS.md` の「2」）。**出典を増やすのは、ユーザーが決めたときだけです。** 自作の問題の根拠にする資料は、ここではなく `docs/<試験ID>/sources.md` にあります。

**取り込んだ問題の出典**は、MIT ライセンスで公開されている次の2つの問題集**だけ**です。

| 試験ID | 出典 | commit | 問題数 | ライセンス | 出典の略号 |
|---|---|---|---|---|---|
| `ccdv-f` | [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) | `f3f7759c4fff3244ff88ae9bafeb1a2a72890180` | 180 | MIT | `bz` |
| `ccar-p` | [bajor/claude-architect-professional-quiz](https://github.com/bajor/claude-architect-professional-quiz) | `05b068db2529b69ea76a2104dae0fd4c197d4d98` | 228 | MIT | `bj` |

- 取り込むときは、必ず上の commit を使ってください（`git checkout <commit>`）。
- clone 先は `.cache/upstream/`（git の管理対象外）にします。
- 問題の著作権表示は `NOTICE.md` にあります。出典を増やしたら `NOTICE.md` も更新が必要です。

「出典の略号」は、問題ID の中の、どこから来た問題かを示す部分です（`docs/data-format.md` の「3」）。試験の略号（`id_prefix`）とは別のものです。
