# SDD Agent Harness

[![CI](https://github.com/aosiguqq-prog/sdd-agent-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/aosiguqq-prog/sdd-agent-harness/actions/workflows/ci.yml)

[English](README.md) · [日本語](README.ja.md) · **简体中文**

**一个多智能体开发框架（harness）：把一个产品想法，变成经过测试、审查并发布的软件。分工明确的 AI 角色沿着一条带关卡、以规格为驱动的流水线推进开发，所有重要的决定都由人来做。**

它不是让一个 AI 助手「直接把代码写出来」，而是把开发拆成多个阶段（需求整理 → BDD 场景 → 需求定义 → 规格 → 架构 → TDD → 审查 → 评估 → 发布）。每个阶段由一个专职的子智能体负责，职责、输入和产出物都有明确约定。智能体之间不直接对话，而是通过共享「黑板」上的文件协作；每个阶段只有通过关卡，才能进入下一阶段。

框架基于 [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) 的原生机制（子智能体、skill、斜杠命令、hook、`CLAUDE.md`）搭建；不该交给模型的部分，用一个没有外部依赖的小型 Python 引擎实现。

> **现状：开发中。** 这个框架还不是成熟的作品。它通过小步循环不断改进：用它实际开发一个小产品，记录出了什么问题，修改框架，再在下一次开发中确认效果。详见[反馈循环](#反馈循环)和[现状与路线图](#现状与路线图)。

---

## 用这个框架开发的产品

| 产品 | 内容 | 成果 |
|---|---|---|
| **[Pineapple Sweeper（扫菠萝）](https://github.com/aosiguqq-prog/pineapple-sweeper)** · [在线游玩](https://aosiguqq-prog.github.io/pineapple-sweeper/) | 菠萝主题的扫雷游戏，支持电脑和手机，可切换中文、英文、日文（部署在 GitHub Pages 上的静态网站） | 规模 M；689 个测试，语句覆盖率 98 %；验收场景在 Chromium 和 WebKit 上运行；审查阻断问题 0 个；记录了 18 个用户决定和 3 个变更请求及其理由 |
| **[Astrology（占星）](https://github.com/aosiguqq-prog/astrology)** · [打开](https://aosiguqq-prog.github.io/astrology/) | 可离线使用的占星网页应用（本命盘、运势、百科） | 136 个测试；首次预览后用变更模式改版一次 |

本仓库里的 [`products/todo-cli`](products/todo-cli/) 不是正式产品，而是框架第一次端到端验证的记录，作为完整产出物链的示例保留。

每个产品的仓库里都有完整的产出物链：需求画像、Gherkin 场景、编号的需求、规格文档、架构决定、测试、审查和评估报告、决策记录以及发布说明。

## 设计思想

1. **从简单开始，通过小项目逐步成长。** 一开始就把繁重的流程、大量的工具和冗长的设计书用在大型系统上，人就很难跟上 AI 在做什么，框架本身也更难调整。这个框架从一条朴素的流水线出发，每做完一个小产品就改进一次。
2. **人来理解，人来决定。** 阶段内的具体工作由 AI 完成；范围的确定、前提的确认、取舍的判断和发布的批准由人来做。每个决定都连同理由一起记录下来。
3. **不让任何角色给自己打分。** 推进流水线的角色、判断质量的角色和产出成果的角色，始终分开。
4. **能确定的部分就用确定的方式。** 像阶段推进、关卡、预算、中断后恢复这类必须每次给出相同答案的规则，用经过测试的代码实现，而不是写在提示词里。目前负责这部分的是驱动无人值守运行的引擎。只有需要判断或创造的地方才使用模型。
5. **基于证据改进。** 框架的每次修改都来自实际运行中发现的问题，并且可以从运行记录追溯到 issue、提交和更新日志。

## 解决的问题（示例）

下面是目前为止遇到的问题的例子，并不是全部。每当[反馈循环](#反馈循环)发现新的问题，就会增加相应的规则、关卡或角色。

| 「凭感觉编程（vibe coding）」的问题 | 框架的对策 |
|---|---|
| AI 偏离真正想要的东西 | 每个阶段都产出**人能读懂的产出物**（Gherkin、编号的需求、规格），并且必须通过**关卡**才能进入下一阶段 |
| 规模远远超出需求 | **规模预算**（S / M / L）限制场景、需求和规格的数量；超出时必须说明理由 |
| AI 遇到不清楚的地方就默默猜测 | 对话模式下，需求整理和需求定义之后各有一次**假设确认**，由用户逐条确认、修改或删除 |
| 质量全凭运气 | 强制 **TDD**（RED / GREEN / REFACTOR 分别由不同角色负责），并设有**独立的 QA、代码审查和安全审查**角色 |
| 会话太长，上下文被污染 | 每个阶段在**各自的子智能体**里运行，只拿到需要的文件 |
| 事后不知道当初为什么这样决定 | 记录每一步的**活动日志**，以及记下选项和用户理由的**决策记录**（`decisions.md`） |
| 无人值守运行可能无限消耗 token | **步数预算、每次运行的上限、回合数上限**，以及必须经过的**发布前人工确认** |
| 以后要修改就得推倒重来 | **追溯链**（FR ⇄ 场景 ⇄ SPEC ⇄ 测试）让**变更模式**可以做影响分析，只重跑受影响的阶段 |

## 工作原理

### 流水线

```mermaid
flowchart LR
    C([用户]) -->|想法| I[intake]
    I --> B[gherkin-author] --> R[requirements-engineer] --> S[spec-architect] --> A[stack-advisor]
    A --> T[test-author<br/>RED] --> M[implementer<br/>GREEN] --> F[refactorer<br/>REFACTOR]
    F -->|下一个单元| T
    F --> Q[qa-test]
    Q --> CR[code-reviewer] & SR[security-reviewer]
    CR & SR --> E[evaluator]
    E --> G{{发布预览<br/>人工关卡}}
    G -->|批准| RM[release-manager]
    O[[orchestrator]] -. 调度 / 关卡 / 预算 .-> I & B & R & S & A & T & Q & CR & E & RM
```

| 阶段 | 负责角色 | 主要产出物 | 关卡 |
|---|---|---|---|
| 1 需求整理 | intake | `discovery.md`（需求画像、产品规模） | 清晰度检查 · **用户确认假设** |
| 2 BDD | gherkin-author | `features/*.feature` | 每个功能都有场景，且在规模预算内 |
| 3 需求定义 | requirements-engineer | `requirements.md`（FR / NFR、追溯关系） | 每条需求都可追溯 · **用户确认假设** |
| 4 规格 | spec-architect | `spec/*.md` | 没有歧义，可以测试 |
| 5 架构 | stack-advisor | `architecture.md`（技术栈、ADR、发布方式） | 选型有依据 |
| 6 实现 | test-author → implementer → refactorer，由 qa-test 验证 | `src/`、`tests/`、`qa-report.md` | 测试全部通过、覆盖率达标、判定 PASS |
| 7 审查 | code-reviewer ‖ security-reviewer | `review-report.md` | 没有阻断问题 |
| 8 评估 | evaluator | `evaluation-report.md`、`retrospective.md` | 判断目标是否达成，列出框架问题 |
| 9 发布 | release-manager | `release-notes.md`、`CHANGELOG.md`、已发布的仓库 / 网站 | **用户预览并批准** |

驱动流水线的是 orchestrator（总指挥）：它读取状态、把下一步分配给对应角色、检查关卡，并记录每一步。它自己不写产出物，也不判断质量。

### 人在哪些地方参与

除了下面这些节点，流水线会自动推进（对话模式）：

- **需求整理**：用户回答问题，并确定产品规模（S / M / L）。
- **假设确认**（1-intake 和 3-requirements 之后）：把尚未确认的假设列成简短清单，用户逐条确认、修改或删除。
- **各阶段中的决定**：用户每做出一个影响范围、设计、技术或发布的决定，orchestrator 就记入 `decisions.md`（背景、选项、决定、理由、影响），被改动的产出物里注明这个编号。
- **触发安全条件时暂停**：需求太模糊、测试反复失败、审查发现阻断问题、超出预算。
- **发布预览**：唯一必须经过的关卡。用户批准之前，不会推送也不会部署。

### 两种运行方式

| | 对话模式（推荐） | 无人值守模式（headless） |
|---|---|---|
| 方式 | 在仓库根目录以交互方式使用 Claude Code | 引擎用 `claude -p` 依次调用各个角色（`--driver claude-cli`） |
| 由谁推进流水线 | orchestrator（会话中的 Claude），按照 `pipeline.yaml` 推进并更新 `sdd-state.json` | Python 引擎 |
| 人的参与 | 在会话中进行假设确认、做决定、发布预览 | 只在发布关卡；各角色不提问，而是记录自己的假设 |
| 安全措施 | Claude Code 的权限确认和 hook | 每个角色的回合数上限和超时、步数预算、固定的工具许可清单、只允许把包装进产品自己的 `.venv` |
| 记录 | `activity-log.md`、`decisions.md` | 另有 `runs.jsonl`：每次调用的回合数、耗时和估算费用 |

### 主要机制

- **黑板协议。** 所有状态都放在产品文件夹里：`sdd-state.json`（阶段、关卡、模式、技术栈、发布方式、预算）、各阶段的产出物、`activity-log.md` 和 `decisions.md`。每个角色只读需要的内容，写回自己的产出物，所以随时中断都能恢复。引擎只写回自己负责的字段，不会覆盖角色写入的内容。
- **声明式流水线。** 阶段、角色、输入、产出物、确认点和关卡都声明在 [`framework/pipeline/pipeline.yaml`](framework/pipeline/pipeline.yaml) 里。
- **可替换驱动的确定性引擎。** [`framework/engine/`](framework/engine/) 是一个带关卡、预算和恢复功能的状态机，有离线单元测试。它负责驱动无人值守运行，也可以用来创建产品；对话模式下，由 orchestrator 使用同一套流水线定义和状态文件，自己推进流水线。由谁来做具体工作，由驱动决定：`manual`（人或交互式会话）、`claude`（Agent SDK）、`claude-cli`（无人值守的 Claude Code，可以用 Claude 订阅运行）。
- **用 hook 把「提醒」变成「强制」。** [`framework/hooks/`](framework/hooks/)：每次请求前检查阶段和 skill，并提供准确的当前时间；每次编辑后运行 lint 和类型检查；拦截危险的 shell 命令；会话开始时汇总进度。所有 hook 在自身出错时都不会阻断工作。
- **可替换的技术栈。** 需求和规格与技术无关；从第 5 阶段开始，由技术栈配置（[`framework/stacks/`](framework/stacks/)，如 `python`、`web-ts`）决定目录结构、测试工具、覆盖率门槛和构建命令。
- **发布方式。** stack-advisor 在第 5 阶段决定发布方式。静态网站（只有文件、没有后端、运行时不需要密钥）用现成的 GitHub Actions 工作流部署到 **GitHub Pages**；其他产品推送到各自的 GitHub 仓库。
- **变更模式。** 对已有产品的变更请求，会基于追溯链做影响分析，只重跑受影响的阶段，经过回归测试后作为新版本发布。

## 反馈循环

框架本身也用对待产品的同一套纪律来改进。

```mermaid
flowchart LR
    RUN[开发一个产品] --> RETRO[evaluator 写<br/>retrospective.md]
    RETRO --> TRIAGE{人工筛选}
    TRIAGE -->|采纳| ISSUE[harness-feedback issue]
    TRIAGE -->|不采纳，记录理由| X[关闭]
    ISSUE --> FIX[提交：fixes #n]
    FIX --> LOG[记入 CHANGELOG<br/>+ benchmarks/ 运行记录]
    LOG --> RUN
```

- evaluator 会附上证据提出框架的问题，但**从不直接修改框架**；由人来决定。
- 采纳的问题记成带 `harness-feedback` 标签的 [issue](https://github.com/aosiguqq-prog/sdd-agent-harness/issues?q=label%3Aharness-feedback)，用关闭它的提交来修复，并连同发现它的那次运行一起记入 [`CHANGELOG.md`](CHANGELOG.md)。
- [`benchmarks/runs/`](benchmarks/runs/) 里的运行记录保存了证据（指标、日志、报告），方便和下一次运行对比。

例子：无人值守的试运行 [`RUN-2026-11-08-habit-tracker`](benchmarks/runs/2026-11-08-habit-tracker/)（调用角色 11 次、335 个回合、58 分钟、人工介入 2 次）中，采纳了 8 个问题，包括规模膨胀、时间戳靠猜、缺少 QA 判定、假设没有经过确认等。它们作为 issue #1–#8 修复后，在 Pineapple Sweeper 的开发中得到了检验。

## 目录结构

```
.
├── CLAUDE.md              # 所有智能体共同遵守的规则（黑板、自主运行、分权、反馈循环）
├── CHANGELOG.md           # 框架的更新日志，每条都关联 issue 和发现问题的那次运行
├── .claude/               # Claude Code 配置：settings.json 里的 hook；agents / skills / commands 链接到 framework/
├── .github/               # CI（lint + 测试）和 harness-feedback 的 issue 模板
├── framework/             # 可复用的核心（「工厂」）
│   ├── pipeline/          #   pipeline.yaml：阶段、角色、关卡、确认点、模式
│   ├── agents/            #   14 个子智能体的角色定义
│   ├── skills/            #   方法：需求整理、BDD / Gherkin、规格编写、TDD 循环、变更管理
│   ├── commands/          #   /build 和 /sdd-* 斜杠命令
│   ├── engine/            #   确定性执行引擎：状态机、关卡、预算、恢复、驱动、测试
│   ├── hooks/             #   护栏层（Claude Code hook）
│   ├── stacks/            #   技术栈配置（python、web-ts、模板）
│   ├── templates/         #   各阶段的产出物模板、决策记录、GitHub Pages 工作流
│   ├── prompts/           #   可复用的提示词库
│   └── gates/             #   完成标准（Definition of Done）、规模预算
├── products/              # 开发产品的地方
│   ├── _template/         #   新产品的骨架
│   └── todo-cli/          #   示例：一次运行的完整产出物链（其他产品放在各自的仓库里）
├── benchmarks/            # 运行记录：每次运行的证据和指标
└── references/            # 框架层面的决策记录和经验教训
```

## 快速开始

需要：Python 3.10 以上；使用智能体开发时还需要 [Claude Code](https://docs.claude.com/en/docs/claude-code/overview)。

**用对话模式开发产品（推荐）**

```text
claude                                    # 在仓库根目录打开 Claude Code
> 我想做一个网页版的扫雷游戏                 # 或者：/build <想法>
```

orchestrator 会从需求整理开始，带你逐个阶段推进，并在上面提到的确认点停下来。随时可以用 `/sdd-status <产品名>` 查看进度；按阶段推进的命令依次是 `/sdd-new` → `/sdd-bdd` → `/sdd-spec` → `/sdd-implement` → `/sdd-review` → `/sdd-release`。

**用引擎驱动状态机**

```bash
PYTHONPATH=framework python3 -m engine new habit-tracker --desc "a command-line habit tracker"
PYTHONPATH=framework python3 -m engine run habit-tracker --driver claude-cli   # 无人值守：各角色通过 `claude -p` 运行
PYTHONPATH=framework python3 -m engine status habit-tracker
PYTHONPATH=framework python3 -m engine run habit-tracker --approve-release     # 预览之后
```

**运行测试**

```bash
PYTHONPATH=framework python3 -m unittest engine.tests.test_engine            # 引擎：13 个测试
cd products/todo-cli && PYTHONPATH=src python3 -m unittest discover -s tests  # 示例产品：31 个测试
```

## 现状与路线图

- ✅ 流水线、14 个角色、skill、命令、模板、hook 和关卡，可在 Claude Code 中使用
- ✅ 确定性引擎（状态机、关卡、预算、恢复、活动日志），有离线测试和 CI
- ✅ 无人值守驱动（`claude -p`）和每次调用的指标；第一次完整试运行已记录在 `benchmarks/`
- ✅ 反馈循环：复盘 → 筛选 → issue → 修复 → 更新日志 → 运行记录（目前共 11 个 issue）
- ✅ 对话模式的控制：规模预算、假设确认、决策记录
- ✅ 发布到 GitHub；静态网站部署到 GitHub Pages
- 🔄 筛选 Pineapple Sweeper 的复盘结果（例如：发布推送的权限、更新 Pages 工作流里 GitHub Actions 的版本）
- 🔜 无人值守模式：预先输入详细需求，以及在引擎中按单元循环 TDD（[#9](https://github.com/aosiguqq-prog/sdd-agent-harness/issues/9)）
- 🔜 更有代表性的产品：多智能体投资研究助手（LangGraph、市场数据的自定义 MCP 服务器、基于企业公告的 RAG）

## 作者

Yan Sang（桑艳）— [LinkedIn](https://www.linkedin.com/in/yan-sang/)

## 许可证

[MIT](LICENSE)
