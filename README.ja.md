# SDD Agent Harness

[![CI](https://github.com/aosiguqq-prog/sdd-agent-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/aosiguqq-prog/sdd-agent-harness/actions/workflows/ci.yml)

[English](README.md) · **日本語** · [简体中文](README.zh-CN.md)

**プロダクトのアイデアを、テスト・レビュー済みのソフトウェアとしてリリースまで導くマルチエージェントのハーネスです。役割の異なるAIエージェントが、ゲート付きの仕様駆動パイプラインに沿って開発を進め、重要な判断はすべて人が行います。**

1つのAIアシスタントに「コードを書いて」と頼むのではなく、開発を工程（要件の整理 → BDDシナリオ → 要件定義 → 仕様 → 設計 → TDD → レビュー → 評価 → リリース）に分けます。各工程は、責任範囲・入力・成果物が明確に決められた専任のサブエージェントが担当します。エージェント同士は会話せず、共有の「黒板」上のファイルを介して連携します。各工程はゲートを通過したときだけ次に進みます。

[Claude Code](https://docs.claude.com/en/docs/claude-code/overview) の標準機能（サブエージェント、スキル、スラッシュコマンド、フック、`CLAUDE.md`）の上に構築し、モデルに任せるべきでない部分は、依存ライブラリのない小さな Python エンジンで実装しています。

> **現状：開発途中です。** このハーネスは完成品ではありません。小規模なプロダクトを実際に開発し、うまくいかなかった点を記録してフレームワークを修正し、次の開発で効果を確かめる、という小さなサイクルで改善を続けています。[フィードバックループ](#フィードバックループ) と [現状とロードマップ](#現状とロードマップ) をご覧ください。

---

## このハーネスで開発したプロダクト

| プロダクト | 内容 | 実績 |
|---|---|---|
| **[Pineapple Sweeper](https://github.com/aosiguqq-prog/pineapple-sweeper)** · [遊んでみる](https://aosiguqq-prog.github.io/pineapple-sweeper/) | パイナップルをテーマにしたマインスイーパー。PCとスマートフォンに対応し、中国語・英語・日本語で遊べる（GitHub Pages 上の静的サイト） | 規模 M。テスト 689 件、命令網羅率 98 %。受け入れシナリオを Chromium と WebKit で実行。レビューのブロッカー 0 件。顧客の判断 18 件と変更要求 3 件を、理由とともに記録 |
| **[Astrology](https://github.com/aosiguqq-prog/astrology)** · [開く](https://aosiguqq-prog.github.io/astrology/) | オフラインで動く占星術 Web アプリ（ネイタルチャート、運勢、百科事典） | テスト 136 件。初回プレビュー後に変更モードで 1 回改修 |

このリポジトリ内の [`products/todo-cli`](products/todo-cli/) はプロダクトではなく、最初のエンドツーエンド検証の記録で、成果物一式のサンプルとして残しています。

各プロダクトのリポジトリには、要件プロファイル、Gherkin シナリオ、番号付きの要件、仕様書、設計判断、テスト、レビュー・評価レポート、判断記録、リリースノートまでの成果物一式が含まれています。

## 設計思想

1. **シンプルに始め、小さな開発を重ねて育てる。** 大規模なシステムに、最初から重いプロセスや多くのツール、長い設計書を持ち込むと、AIが何をしているのかを人が追いきれなくなり、ハーネス自体の調整も難しくなります。このハーネスは素朴なパイプラインから始め、小さなプロダクトを1つ作るたびに改善しています。
2. **人が理解し、人が決める。** 工程の中の作業はAIが行い、範囲の決定、前提の確認、トレードオフの判断、リリースの承認は人が行います。判断はすべて理由とともに記録します。
3. **自分の成果物を自分で承認しない。** 工程を進める役割、品質を判定する役割、成果物を作る役割は、常に別々です。
4. **決定論的にできる部分は決定論的に。** 工程の進行、ゲート、予算、中断からの再開のように、常に同じ答えを出すべきルールは、プロンプトではなくテスト済みのコードで実装します。現在はヘッドレス実行を動かすエンジンがこれにあたります。モデルを使うのは、判断や創造が必要な部分だけです。
5. **根拠に基づいて改善する。** フレームワークの変更は、実際の開発で見つかった問題から生まれます。どの変更も、実行記録 → Issue → コミット → 変更履歴とたどれるようにしています。

## 解決する課題（例）

これまでに見つかった課題の例で、すべてではありません。[フィードバックループ](#フィードバックループ)で新しい課題が見つかるたびに、ルール・ゲート・役割が追加されます。

| 「バイブコーディング」の問題 | ハーネスでの対処 |
|---|---|
| AIが本来の意図から外れていく | どの工程も **人が読める成果物**（Gherkin、番号付きの要件、仕様書）を作り、**ゲート**を通過しないと次に進めない |
| 規模が依頼の範囲を大きく超えて膨らむ | **規模予算**（S / M / L）でシナリオ・要件・仕様の数に上限を設け、超える場合は理由が必要 |
| AIが不明点を黙って推測で埋める | 対話モードでは、要件の整理と要件定義の後に **前提の確認** を行い、顧客が前提を1つずつ確認・修正・削除する |
| 品質が運に左右される | **TDD** を必須とし（RED / GREEN / REFACTOR を別の役割が担当）、さらに **独立した QA・コードレビュー・セキュリティレビュー** の役割を置く |
| 長いセッションでコンテキストが汚れる | 各工程は、必要なファイルだけを持つ **専用のサブエージェント** で実行する |
| なぜその判断をしたのかが分からなくなる | すべてのステップを記録する **活動ログ** と、選択肢と顧客の理由を残す **判断記録**（`decisions.md`） |
| 無人実行でトークンを際限なく消費する | **ステップ予算、実行ごとの上限、ターン数の上限**、そして必須の **リリース前の人による確認** |
| 後からの変更が作り直しになる | **トレーサビリティ**（FR ⇄ シナリオ ⇄ SPEC ⇄ テスト）により、**変更モード** で影響分析と必要な工程だけの再実行ができる |

## 仕組み

### パイプライン

```mermaid
flowchart LR
    C([顧客]) -->|アイデア| I[intake]
    I --> B[gherkin-author] --> R[requirements-engineer] --> S[spec-architect] --> A[stack-advisor]
    A --> T[test-author<br/>RED] --> M[implementer<br/>GREEN] --> F[refactorer<br/>REFACTOR]
    F -->|次の単位| T
    F --> Q[qa-test]
    Q --> CR[code-reviewer] & SR[security-reviewer]
    CR & SR --> E[evaluator]
    E --> G{{リリース前の確認<br/>人によるゲート}}
    G -->|承認| RM[release-manager]
    O[[orchestrator]] -. 割り当て / ゲート / 予算 .-> I & B & R & S & A & T & Q & CR & E & RM
```

| 工程 | 担当 | 主な成果物 | ゲート |
|---|---|---|---|
| 1 要件の整理 | intake | `discovery.md`（要件プロファイル、規模） | 明確さのチェック · **顧客が前提を確認** |
| 2 BDD | gherkin-author | `features/*.feature` | 全機能にシナリオがあり、規模予算内 |
| 3 要件定義 | requirements-engineer | `requirements.md`（FR / NFR、トレーサビリティ） | 全要件が追跡可能 · **顧客が前提を確認** |
| 4 仕様 | spec-architect | `spec/*.md` | 曖昧さがなく、テスト可能 |
| 5 設計 | stack-advisor | `architecture.md`（技術スタック、ADR、リリース先） | 選定の根拠がある |
| 6 実装 | test-author → implementer → refactorer、qa-test が検証 | `src/`、`tests/`、`qa-report.md` | 全テスト成功、カバレッジ基準達成、判定 PASS |
| 7 レビュー | code-reviewer ‖ security-reviewer | `review-report.md` | ブロッカーなし |
| 8 評価 | evaluator | `evaluation-report.md`、`retrospective.md` | 目標達成度を判定し、フレームワークの課題を列挙 |
| 9 リリース | release-manager | `release-notes.md`、`CHANGELOG.md`、公開されたリポジトリ / サイト | **顧客がプレビューして承認** |

パイプラインを動かすのは orchestrator です。状態を読み、次の役割に作業を割り当て、ゲートを確認し、すべてのステップを記録します。成果物を書くことも、品質を判定することもしません。

### 人が関わる場面

以下の場面以外では、ラインは自動で進みます（対話モード）。

- **要件の整理**：顧客が質問に答え、プロダクトの規模（S / M / L）を決める。
- **前提の確認**（1-intake と 3-requirements の後）：未確認の前提を短い一覧で示し、顧客が1つずつ確認・修正・削除する。
- **各工程での判断**：顧客が範囲・設計・技術・リリースに関わる判断をするたびに、orchestrator が `decisions.md` に記録し（背景、選択肢、判断、理由、影響）、変更された成果物にはその ID を記す。
- **安全条件による一時停止**：要件が曖昧すぎる、テストが繰り返し失敗する、レビューでブロッカーが見つかった、予算を超えた場合。
- **リリース前の確認**：唯一の必須ゲート。顧客が承認するまで、プッシュもデプロイも行わない。

### 2つの実行方法

| | 対話モード（推奨） | ヘッドレスモード |
|---|---|---|
| 方法 | リポジトリのルートで Claude Code を対話的に使う | エンジンが各役割を `claude -p` で呼び出す（`--driver claude-cli`） |
| 工程を進める主体 | orchestrator（セッション内の Claude）。`pipeline.yaml` に従い、`sdd-state.json` を更新 | Python エンジン |
| 人の関わり | セッション内で前提の確認、判断、リリース前の確認 | リリース前のゲートのみ。各役割は質問せず、前提を記録する |
| 安全策 | Claude Code の権限確認とフック | 役割ごとのターン数上限とタイムアウト、ステップ予算、固定の許可ツール一覧、パッケージはプロダクト専用の `.venv` にのみインストール可 |
| 記録 | `activity-log.md`、`decisions.md` | 加えて `runs.jsonl`（呼び出しごとのターン数、所要時間、推定コスト） |

### 主な仕組み

- **黒板プロトコル。** 状態はすべてプロダクトのフォルダに置きます。`sdd-state.json`（工程、ゲート、モード、技術スタック、リリース先、予算）、各工程の成果物、`activity-log.md`、`decisions.md` です。各役割は必要なものだけを読み、成果物を書き戻すため、中断しても再開できます。エンジンは自分が管理する項目だけを書き戻すので、役割が書いた内容を消しません。
- **宣言的なパイプライン。** 工程、役割、入力、成果物、確認ポイント、ゲートは [`framework/pipeline/pipeline.yaml`](framework/pipeline/pipeline.yaml) に宣言しています。
- **差し替え可能なドライバーを持つ決定論的エンジン。** [`framework/engine/`](framework/engine/) は、ゲート・予算・再開を備えた状態機械で、オフラインの単体テストがあります。ヘッドレス実行を動かし、プロダクトの作成にも使えます。対話モードでは、orchestrator が同じパイプライン定義と状態ファイルを使って、自ら工程を進めます。作業を誰が行うかはドライバーで決まります：`manual`（人または対話セッション）、`claude`（Agent SDK）、`claude-cli`（ヘッドレスの Claude Code。Claude のサブスクリプションで利用可能）。
- **フックで「お願い」を「強制」に。** [`framework/hooks/`](framework/hooks/) では、依頼のたびに工程とスキルの確認を行って正確な現在時刻を渡し、編集のたびに lint・型チェックを実行し、破壊的なシェルコマンドを防ぎ、セッション開始時に進捗を要約します。どのフックも、フック自体が失敗した場合は作業を止めません。
- **差し替え可能な技術スタック。** 要件と仕様は技術に依存しません。工程 5 以降は、スタックのプロファイル（[`framework/stacks/`](framework/stacks/)、例：`python`、`web-ts`）がディレクトリ構成、テストツール、カバレッジ基準、ビルドコマンドを決めます。
- **リリース先。** 工程 5 で stack-advisor がリリース先を決めます。静的サイト（ファイルのみ、バックエンドなし、実行時の秘密情報なし）は、用意された GitHub Actions のワークフローで **GitHub Pages** にデプロイします。それ以外は、プロダクト専用の GitHub リポジトリにプッシュします。
- **変更モード。** 既存プロダクトへの変更要求は、トレーサビリティに基づく影響分析を行い、影響のある工程だけを再実行し、回帰テストを経て新しいバージョンとしてリリースします。

## フィードバックループ

フレームワーク自体も、プロダクトと同じ規律で改善します。

```mermaid
flowchart LR
    RUN[プロダクトを開発] --> RETRO[evaluator が<br/>retrospective.md を作成]
    RETRO --> TRIAGE{人が選別}
    TRIAGE -->|採用| ISSUE[harness-feedback Issue]
    TRIAGE -->|不採用（理由を記録）| X[終了]
    ISSUE --> FIX[コミット：fixes #n]
    FIX --> LOG[CHANGELOG に記録<br/>+ benchmarks/ に実行記録]
    LOG --> RUN
```

- evaluator は根拠とともにフレームワークの課題を提案しますが、**フレームワークを直接変更することはありません**。判断するのは人です。
- 採用した課題は `harness-feedback` ラベル付きの [Issue](https://github.com/aosiguqq-prog/sdd-agent-harness/issues?q=label%3Aharness-feedback) にし、それを閉じるコミットで修正して、見つかった実行とともに [`CHANGELOG.md`](CHANGELOG.md) に記録します。
- [`benchmarks/runs/`](benchmarks/runs/) の実行記録に根拠（指標、ログ、レポート）を残し、次の実行と比較できるようにしています。

例：ヘッドレスでの試行 [`RUN-2026-11-08-habit-tracker`](benchmarks/runs/2026-11-08-habit-tracker/)（役割の呼び出し 11 回、335 ターン、58 分、人の介入 2 回）からは、規模の膨張、推測で書かれたタイムスタンプ、QA 判定の欠落、確認されないままの前提など 8 件の課題が採用されました。これらを Issue #1〜#8 として修正し、その効果を Pineapple Sweeper の開発で確かめました。

## ディレクトリ構成

```
.
├── CLAUDE.md              # 全エージェント共通のルール（黒板、自律性、権限の分離、フィードバックループ）
├── CHANGELOG.md           # フレームワークの変更履歴（Issue と、課題が見つかった実行に紐づく）
├── .claude/               # Claude Code の設定：settings.json のフック。agents / skills / commands は framework/ へのリンク
├── .github/               # CI（lint + テスト）と harness-feedback の Issue テンプレート
├── framework/             # 再利用できる中核部分（「工場」）
│   ├── pipeline/          #   pipeline.yaml：工程、役割、ゲート、確認ポイント、モード
│   ├── agents/            #   14 のサブエージェントの役割定義
│   ├── skills/            #   手法：要件の整理、BDD / Gherkin、仕様の作成、TDD ループ、変更管理
│   ├── commands/          #   /build と /sdd-* のスラッシュコマンド
│   ├── engine/            #   決定論的な実行エンジン：状態機械、ゲート、予算、再開、ドライバー、テスト
│   ├── hooks/             #   ガード層（Claude Code のフック）
│   ├── stacks/            #   技術スタックのプロファイル（python、web-ts、テンプレート）
│   ├── templates/         #   各工程の成果物テンプレート、判断記録、GitHub Pages 用ワークフロー
│   ├── prompts/           #   再利用できるプロンプト集
│   └── gates/             #   完了の定義（Definition of Done）、規模予算
├── products/              # プロダクトを開発する場所
│   ├── _template/         #   新しいプロダクトのひな形
│   └── todo-cli/          #   サンプル：1回の実行の成果物一式（他のプロダクトはそれぞれ専用のリポジトリ）
├── benchmarks/            # 実行記録：各実行の根拠と指標
└── references/            # フレームワークレベルの判断記録と教訓
```

## クイックスタート

必要なもの：Python 3.10 以上。エージェントによる開発には [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) も必要です。

**対話モードでプロダクトを開発する（推奨）**

```text
claude                                    # リポジトリのルートで Claude Code を開く
> Webで遊べるマインスイーパーを作りたい     # または：/build <アイデア>
```

orchestrator が要件の整理から始め、前述の確認ポイントで止まりながら各工程を進めます。進捗は `/sdd-status <プロダクト名>` でいつでも確認できます。工程ごとに進める場合は `/sdd-new` → `/sdd-bdd` → `/sdd-spec` → `/sdd-implement` → `/sdd-review` → `/sdd-release` です。

**エンジンで状態機械を動かす**

```bash
PYTHONPATH=framework python3 -m engine new habit-tracker --desc "a command-line habit tracker"
PYTHONPATH=framework python3 -m engine run habit-tracker --driver claude-cli   # ヘッドレス：各役割を `claude -p` で実行
PYTHONPATH=framework python3 -m engine status habit-tracker
PYTHONPATH=framework python3 -m engine run habit-tracker --approve-release     # プレビューの後で
```

**テストを実行する**

```bash
PYTHONPATH=framework python3 -m unittest engine.tests.test_engine            # エンジン：13 件
cd products/todo-cli && PYTHONPATH=src python3 -m unittest discover -s tests  # サンプル：31 件
```

## 現状とロードマップ

- ✅ パイプライン、14 の役割、スキル、コマンド、テンプレート、フック、ゲート（Claude Code 上で利用可能）
- ✅ 決定論的エンジン（状態機械、ゲート、予算、再開、活動ログ）、オフラインテストと CI
- ✅ ヘッドレス用ドライバー（`claude -p`）と呼び出しごとの指標。最初の試行を `benchmarks/` に記録
- ✅ フィードバックループ：振り返り → 選別 → Issue → 修正 → 変更履歴 → 実行記録（これまでに Issue 11 件）
- ✅ 対話モードでの制御：規模予算、前提の確認、判断記録
- ✅ GitHub へのリリース、静的サイトの GitHub Pages へのデプロイ
- 🔄 Pineapple Sweeper の振り返りの選別（例：リリース時のプッシュの権限、Pages 用ワークフローの GitHub Actions のバージョン更新）
- 🔜 ヘッドレスモード：詳細な要件の事前入力と、エンジン内での単位ごとの TDD ループ（[#9](https://github.com/aosiguqq-prog/sdd-agent-harness/issues/9)）
- 🔜 より実践的なプロダクト：マルチエージェントによる投資リサーチアシスタント（LangGraph、市場データ用の独自 MCP サーバー、企業開示資料の RAG）

## 作者

Yan Sang（桑艶）— [LinkedIn](https://www.linkedin.com/in/yan-sang/)

## ライセンス

[MIT](LICENSE)
