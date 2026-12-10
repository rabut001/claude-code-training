# Claude認定試験 日本語問題集

Anthropic の Claude 認定試験（CCDV-F・CCAR-P・CCAR-F）の練習問題を日本語にし、
スマホで解けるようにした非公式の問題集アプリです。

- **CCDV-F**（Claude Certified Developer – Foundations）：180問（2026/12/06 以前の試験ガイドに対応）
- **CCAR-P**（Claude Certified Architect – Professional）：228問（2026/12/06 以前の試験ガイドに対応）
- **CCAR-F**（Claude Certified Architect – Foundations）：180問（試験ガイド v1.1 と公式資料をもとに自作）

CCDV-F と CCAR-P は、どちらも 2026/12/07 から試験ガイドが改訂され、出題範囲・分野の配分・問題数が変わります。
この問題集は改訂後の試験には対応していません。改訂後の試験に対応するときは、アプリの中で別の試験（例：「CCDV-F（2026/12/07 以降）」）として追加します。

CCDV-F と CCAR-P の問題は、MIT ライセンスで公開されている問題集を和訳したものです。
CCAR-F の問題は、Anthropic の公式資料をもとに、このアプリの作成者が英語で書いて和訳したものです。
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

このアプリ（コード、ツール、ドキュメント、CCAR-F の問題の英語の原文、問題の日本語訳と補足）は [MIT ライセンス](LICENSE) で公開しています。

- CCDV-F と CCAR-P の問題の英語の原文の著作権は、元の問題集の作者にあります（どちらも MIT ライセンス）。日本語訳と補足は原文をもとに作ったものなので、これらの問題を利用するときは、[NOTICE.md](NOTICE.md) にある元の問題集の著作権表示とライセンス文も残してください。
- CCAR-F の問題は、英語の原文・日本語訳・補足のすべてをこのアプリの作成者が書いたものです。このアプリの著作権表示とライセンス文だけで利用できます。
- リンク先の外部のドキュメント、試験ガイドからの引用、商標は、このライセンスの対象外です。それぞれの権利者に帰属します。「Claude」は Anthropic, PBC の商標です。
