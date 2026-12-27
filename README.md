# Claude認定試験 日本語問題集

> **English speakers:** this repository includes 742 original practice questions written in English, free to use under the MIT License. See [English](#english).

Anthropic の Claude 認定試験（CCDV-F・CCDV-P・CCAR-F・CCAR-P）の練習問題を日本語にし、
スマホで解けるようにした非公式の問題集アプリです。

- **CCDV-F**（Claude Certified Developer – Foundations）：180問（2026/12/06 以前の試験ガイドに対応）
- **CCDV-F（2026/12/07 以降）**：180問（2026/12/07 以降の試験ガイド v1.1 と公式資料をもとに自作）
- **CCDV-P**（Claude Certified Developer – Professional）：180問（2026年11月の試験ガイド v1.0 と公式資料をもとに自作）
- **CCAR-P**（Claude Certified Architect – Professional）：228問（2026/12/06 以前の試験ガイドに対応）
- **CCAR-P（2026/12/07 以降）**：180問（2026/12/07 以降の試験ガイド v1.1 と公式資料をもとに自作）
- **CCAR-F（2026/12/10 以降）**（Claude Certified Architect – Foundations）：187問（2026/12/10 以降の試験ガイド v1.2 と公式資料をもとに自作。165問は、下の CCAR-F と同じ問題）
- **CCAR-F**：180問（2026/12/09 以前の試験ガイド v1.1 と公式資料をもとに自作）

CCDV-F と CCAR-P は、どちらも 2026/12/07 から試験ガイドが改訂され、出題範囲・分野の配分・問題数が変わりました。
アプリでは、改訂の前と後を別の試験として扱います（「CCDV-F（2026/12/07 以降）」「CCAR-P（2026/12/07 以降）」）。
CCAR-F は 2026/12/10 から試験ガイドが v1.2 になり、複数選ぶ形式がなくなって、出題範囲に項目が足されました（分野の配分と問題数は同じです）。こちらも、改訂の前と後を別の試験として扱います。

CCDV-F と CCAR-P（どちらも 2026/12/06 以前）の問題は、MIT ライセンスで公開されている問題集を和訳したものです。
CCAR-F（どちらの版も）、CCDV-F・CCAR-P（2026/12/07 以降）、CCDV-P の問題は、Anthropic の公式資料をもとに、このアプリの作成者が英語で書いて和訳したものです。
出典と著作権表示は [NOTICE.md](NOTICE.md) を参照してください。
本番の試験問題ではありません。Anthropic とは関係のない、個人の学習用プロジェクトです。

## 使い方

公開 URL：**https://rabut001.github.io/claude-code-training/**

スマホでこの URL を開き、「ホーム画面に追加」してください。一度開けばオフラインでも使えます。

## 開発

ルールと分担は [AGENTS.md](AGENTS.md) にまとめています。
Python などは Docker コンテナの中で動かします（Docker と Docker Compose が必要です）。

```bash
./dev check    # テスト → 検証 → ビルド
./dev serve    # http://localhost:8000 で確認
./dev help     # すべてのコマンド
```

## ライセンス

このアプリ（コード、ツール、ドキュメント、CCAR-F（どちらの版も）、CCDV-F・CCAR-P（2026/12/07 以降）、CCDV-P の問題の英語の原文、問題の日本語訳と補足）は [MIT ライセンス](LICENSE) で公開しています。

- CCDV-F と CCAR-P（どちらも 2026/12/06 以前）の問題の英語の原文の著作権は、元の問題集の作者にあります（どちらも MIT ライセンス）。日本語訳と補足は原文をもとに作ったものなので、これらの問題を利用するときは、[NOTICE.md](NOTICE.md) にある元の問題集の著作権表示とライセンス文も残してください。
- CCAR-F（どちらの版も）、CCDV-F・CCAR-P（2026/12/07 以降）、CCDV-P の問題は、英語の原文・日本語訳・補足のすべてをこのアプリの作成者が書いたものです。このアプリの著作権表示とライセンス文だけで利用できます。
- リンク先の外部のドキュメント、試験ガイドからの引用、商標は、このライセンスの対象外です。それぞれの権利者に帰属します。「Claude」は Anthropic, PBC の商標です。

## English

This is an unofficial practice-question app for Anthropic's Claude certification exams, made for Japanese learners.
Every question is stored in English as well as Japanese, and **742 of the questions were written for this project in English** (13 of these are single-answer rewrites of multiple-response questions in the older CCAR-F set).
You are welcome to use these original questions under the MIT License.

### Original English questions

| Exam | Exam guide | Questions | Folder |
|---|---|---|---|
| CCAR-F (Claude Certified Architect – Foundations) | v1.2 (from 2026-12-10) | 187 (165 of them are the same as in the v1.1 set) | [`data/questions/ccar-f-2612/`](data/questions/ccar-f-2612/) |
| CCAR-F (Claude Certified Architect – Foundations) | v1.1 (until 2026-12-09) | 180 | [`data/questions/ccar-f/`](data/questions/ccar-f/) |
| CCDV-F (Claude Certified Developer – Foundations) | v1.1 (from 2026-12-07) | 180 | [`data/questions/ccdv-f-2612/`](data/questions/ccdv-f-2612/) |
| CCDV-P (Claude Certified Developer – Professional) | v1.0 (November 2026) | 180 | [`data/questions/ccdv-p/`](data/questions/ccdv-p/) |
| CCAR-P (Claude Certified Architect – Professional) | v1.1 (from 2026-12-07) | 180 | [`data/questions/ccar-p-2612/`](data/questions/ccar-p-2612/) |

- **Sources:** written by the author of this app using only official material: the exam guide, Anthropic's documentation (Claude Code, Agent SDK, Claude API), the MCP specification, and Anthropic's engineering and research articles. No third-party question banks and no real exam questions were used. Where the current documentation differs from the exam guide, the answers follow the exam guide.
- **Format:** one JSON file per question. `en` has the question, the options, a note on why each option is right or wrong, and an explanation; `answer` has the IDs of the correct options; `references` links to the official documentation. The full format is in [docs/data-format.md](docs/data-format.md) (in Japanese). Question IDs never change, so you can safely refer to them.
- **In the app:** open https://rabut001.github.io/claude-code-training/ , tap ⚙ (settings) and choose 英語 (English) under 表示する言語, or tap the "English" button on any question. The menus are in Japanese, but the questions, options, and explanations are shown in English.

### License

The original questions above (the English text, the Japanese translations, and the supplements) are released under the [MIT License](LICENSE).
You may use, copy, modify, and redistribute them, for example in your own study app or materials, commercial or not, as long as you keep the copyright notice and the license text from [LICENSE](LICENSE).

- The other two sets, CCDV-F and CCAR-P for the exam guides up to 2026-12-06 ([`data/questions/ccdv-f/`](data/questions/ccdv-f/), [`data/questions/ccar-p/`](data/questions/ccar-p/)), were not written for this project. Their English text comes from [Breeganzo/CCDV-F-Preparation](https://github.com/Breeganzo/CCDV-F-Preparation) and [bajor/claude-architect-professional-quiz](https://github.com/bajor/claude-architect-professional-quiz) (both MIT). For the English questions, please use those repositories. If you reuse these questions from here, keep their copyright notices and license texts as well ([NOTICE.md](NOTICE.md)).
- Linked external documents, quotations from the exam guides, and trademarks are not covered by this license. They belong to their respective owners.
- This is a personal study project, not affiliated with or endorsed by Anthropic. These are not real exam questions, and they may contain mistakes. "Claude" is a trademark of Anthropic, PBC.
