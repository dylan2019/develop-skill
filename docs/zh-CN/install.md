# 安装与迁移说明

本仓库采用 `template/ + docs/` 结构：

- `template/`：复制到业务项目中的最小运行模板
- `docs/`：模板仓库自身文档，不复制到业务项目

推荐阅读顺序：

1. [install.md](install.md)
2. [first-init-prompts.md](first-init-prompts.md)
3. [checklist.md](checklist.md)
4. [examples.md](examples.md)

## 先区分两种接入场景

### 场景 1：新项目

适用于以下情况：

- 新仓库刚创建，还没有稳定的业务代码和工程约束
- 想直接以这套模板作为 AI 协作基线

这类项目通常可以直接使用 `template/` 中的默认内容作为起点，再按项目实际情况逐步补充规则。

### 场景 2：已有项目首次接入

适用于以下情况：

- 项目已经有底层框架、业务目录、构建流程、发布规则
- 这是第一次把这套模板复制进现有项目

这类项目不建议“复制完就直接长期使用默认模板”。更合理的第一步是：

1. 先让 AI 熟悉现有项目结构、目录职责、构建方式和约束
2. 再让 AI 帮你优化项目根目录的 `AGENTS.md`
3. 再根据目标工具补齐或优化 `CLAUDE.md`、`GEMINI.md` 这类原生入口
4. 保留模板核心契约，把项目专属约束追加到 `Project-Specific Rules` 或清晰的项目扩展章节，作为后续聊天对话式编程的基础

## 推荐迁移方式

将 `template/` 目录下的内容复制到目标项目根目录：

```text
template/
  AGENTS.md
  CLAUDE.md
  GEMINI.md
  agents/
  skills/
```

复制后，目标项目根目录应变为：

```text
<target-project>/
  AGENTS.md
  CLAUDE.md
  GEMINI.md
  agents/
  skills/
```

说明：

- `AGENTS.md`：共享规则主文件
- `CLAUDE.md`：Claude / Claude Code 兼容入口
- `GEMINI.md`：Antigravity / Gemini 风格工具兼容入口
- `agents/`、`skills/`：模板提供的 agent / skill 资产

## 新项目如何接入

新项目一般可以直接按上述方式复制，并以模板默认内容作为初始版本。

复制后建议优先补充：

- 目录职责
- 命名规范
- 构建和测试命令
- 发布与回滚约束
- 禁止 AI 修改的目录、文件或环境配置

## 已有项目首次接入怎么做

已有项目第一次接入时，也同样复制 `template/` 的内容，但复制完成后不要止步于“模板已存在”。

推荐第一句就这样发给 AI：

```text
先熟悉一下项目结构、技术栈、构建测试方式 and 现有规范，然后帮我初始化这一套 AI 协作入口：以 AGENTS.md 作为公共规则主文件，再根据当前项目补齐或优化 CLAUDE.md 和 GEMINI.md，确保后续整个项目可以稳定进行聊天对话式编程。注意：AGENTS.md 里的 Available skills、How to use skills、ai_deliverables Delivery Contract 是模板核心契约，必须保留，不要删除、缩写或弱化；项目专属规则请追加到 Project-Specific Rules 或清晰的项目扩展章节。先给我计划和合并策略，确认后再改文件。
```

更多可直接复制的版本见：[first-init-prompts.md](first-init-prompts.md)

这句话的目的不是直接做业务需求，而是先完成接入适配：

- 识别项目当前技术栈、目录边界和工程命令
- 保留模板核心契约，把项目专属约束追加到项目扩展章节
- 让工具原生入口与共享规则主文件保持一致
- 保留项目现有规则，避免模板反向覆盖业务项目约定
- 为后续 requirements / design / tasks / plan / code / review / test / quality / ops 流程打好基础

## 合并原则

If 目标项目已经有 `AGENTS.md`，不要直接覆盖，应合并以下内容：

- `Available skills`
- skill 选择规则
- “先计划、确认后实施”的执行约束
- `ai_deliverables Delivery Contract`
- `Project-Specific Rules` 项目扩展区
- spec-driven 扩展技能声明：`quality-gate-workflow`、`security-workflow`、`adr-workflow`、`migration-workflow`

If 目标项目已经有 `CLAUDE.md` 或 `GEMINI.md`，也不要直接覆盖，应优先保留该项目已有的工具专属补充，再把共享规则收敛回 `AGENTS.md`。

If 目标项目没有 `AGENTS.md`，也不要在首次初始化时把模板核心区重写成短摘要。应保留核心区，把项目技术栈、目录职责、命令、发布约束、禁改目录等写入 `Project-Specific Rules`。

目标项目自己已有的内容优先保留：

- 目录规范
- 构建和测试命令
- 发布流程
- 禁改目录、敏感文件、环境约束

## 不建议复制的内容

不要把以下仓库文档一起复制到目标项目：

- `docs/`
- 根目录 `README.md`
- `ai_deliverables/` 中的历史任务记录

## 已有项目首次接入后的完成标准

除了“模板文件已复制”之外，还建议满足以下条件：

- AI 已读过项目现有 `README.md`、构建文件和关键目录
- 项目根目录 `AGENTS.md` 已保留模板核心契约，并补充项目适配规则
- `CLAUDE.md`、`GEMINI.md` 已与保留核心契约后的 `AGENTS.md` 对齐
- 首次对话不再停留在模板说明，而能基于项目结构开展分析和规划
- 能稳定发出类似“先分析并生成计划，等我确认后再改代码”的指令

## 迁移完成标志

- AI 能识别并读取目标项目根目录 `AGENTS.md`
- AI 所用工具能识别并读取对应原生入口文件
- `skills/` 目录结构完整
- 已根据目标项目现状补充目录规范、测试命令、发布规则
- 能在目标项目中发出类似“先按 general-ai-rd-workflow 生成需求规格、设计、任务和计划”的指令

## 下一步

- 先按 [first-init-prompts.md](first-init-prompts.md) 发起首次初始化对话
- 再按 [checklist.md](checklist.md) 检查初始化是否完成
- 最后参考 [examples.md](examples.md) 进入日常需求分析、规划和实施
