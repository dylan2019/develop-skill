# 首次初始化标准对话模板

这个文档提供可直接复制的初始化提示词，用于把本模板接入一个新项目或已有项目。

## 使用原则

- 先复制 `template/` 到目标项目根目录，再发起初始化对话。
- 首次初始化的目标不是“模板文件已经在仓库里”，而是“规则已经按项目现状完成适配”。
- 初始化 `AGENTS.md` 时必须保留模板核心契约：`Available skills`、`How to use skills`、`ai_deliverables Delivery Contract`。
- 项目专属规则应追加到 `Project-Specific Rules` 或清晰的项目扩展章节，不要整篇覆盖模板核心规则。
- 如果任务会改文件，仍应要求 AI 先出计划，确认后再实施。

## 场景 1：已有项目首次接入

这是最推荐的标准版本，适合大多数存量项目：

```text
先熟悉一下项目结构、技术栈、构建测试方式和现有规范，然后帮我初始化这一套 AI 协作入口：以 AGENTS.md 作为公共规则主文件，再根据当前项目补齐或优化 CLAUDE.md 和 GEMINI.md，确保后续整个项目可以稳定进行聊天对话式编程。注意：AGENTS.md 里的 Available skills、How to use skills、ai_deliverables Delivery Contract 是模板核心契约，必须保留，不要删除、缩写或弱化；项目专属规则请追加到 Project-Specific Rules 或清晰的项目扩展章节。先给我计划和合并策略，确认后再改文件。
```

适用条件：

- 项目已经有既有代码和目录结构
- 项目已经有构建、测试、发布或代码评审约束
- 你希望先把 AI 协作规则调顺，再开始做业务需求

## 场景 2：已有项目首次接入，强调保留旧规则

如果项目本身已经有不少现成规范，建议用这个版本：

```text
先熟悉一下当前项目结构、README、构建测试命令、发布方式和现有工程约束，然后帮我初始化这套 AI 协作规则。请保留项目已有规范，不要用模板覆盖项目约定；同时也要保留 AGENTS.md 中的模板核心契约，包括 Available skills、How to use skills、ai_deliverables Delivery Contract，不要删除、缩写或弱化。项目专属规则请追加到 Project-Specific Rules 或清晰的项目扩展章节；CLAUDE.md 和 GEMINI.md 只做薄适配。先输出计划和合并策略，等我确认后再改文件。
```

## 场景 3：新项目初始化

如果是刚创建的新项目，可以用更轻的版本：

```text
请先根据当前项目目录和技术栈初始化这一套 AI 协作入口：建立 AGENTS.md 作为公共规则主文件，并按需要补齐 CLAUDE.md 和 GEMINI.md。AGENTS.md 必须保留模板核心契约，包括 Available skills、How to use skills、ai_deliverables Delivery Contract；项目专属规则追加到 Project-Specific Rules。先帮我梳理目录职责、命名规范、构建测试命令和发布约束，先给计划和文件合并策略，确认后再改文件。
```

## 场景 4：仅初始化 Claude 侧入口

```text
先熟悉一下项目结构和现有规范，然后帮我初始化 Claude 侧入口：以 AGENTS.md 作为共享规则主文件，再根据当前项目补齐或优化 CLAUDE.md。AGENTS.md 必须保留模板核心契约，包括 Available skills、How to use skills、ai_deliverables Delivery Contract；项目专属规则追加到 Project-Specific Rules。先给我计划和合并策略，确认后再改文件。
```

## 场景 5：仅初始化 Antigravity / Gemini 侧入口

```text
先熟悉一下项目结构和现有规范，然后帮我初始化 Antigravity / Gemini 侧入口：以 AGENTS.md 作为共享规则主文件，再根据当前项目补齐或优化 GEMINI.md。AGENTS.md 必须保留模板核心契约，包括 Available skills、How to use skills、ai_deliverables Delivery Contract；项目专属规则追加到 Project-Specific Rules。先给我计划和合并策略，确认后再改文件。
```

## 建议 AI 在首次初始化阶段完成的事情

- 读取 `README.md`、构建文件、关键业务目录和测试入口
- 识别项目技术栈、目录边界、命名风格和受保护文件
- 保留模板核心契约，并把项目专属规则追加到 `AGENTS.md` 的项目扩展章节
- 确认 spec-driven 交付包可用：需求、设计、任务、计划、测试、文档和追踪矩阵
- 确认质量门禁、安全合规、ADR、迁移兼容技能可按项目需要启用
- 将 `CLAUDE.md`、`GEMINI.md` 调整为薄适配入口
- 明确禁止 AI 修改的目录、配置和环境文件

## 初始化完成的判定标准

- `AGENTS.md` 已保留模板核心契约，并补充项目适配规则
- `CLAUDE.md`、`GEMINI.md` 已与 `AGENTS.md` 对齐
- `ai_deliverables` 交付规则已使用 spec-driven 文件集：`00_requirements.md` 到 `05_api_or_usage_doc.md`，并包含 `traceability_matrix.md`
- 初始化对话已经沉淀出计划、确认项和合并策略
- 后续可以稳定发出“先分析并生成计划，等我确认后再改代码”的指令
