# 首轮适配检查清单

把 `template/` 内容复制到目标项目后，建议按下面顺序完成第一轮适配。

建议先阅读：

1. [install.md](install.md)
2. [first-init-prompts.md](first-init-prompts.md)
3. [checklist.md](checklist.md)

## 先判断当前是哪种项目

- [ ] 新项目：可以直接从模板默认内容开始补充项目规则
- [ ] 已有项目：先做项目适配，不要把模板默认文案直接当最终版长期使用

## 必做项

- [ ] 检查目标项目是否已存在 `AGENTS.md`
- [ ] 若已存在，先合并，不直接覆盖
- [ ] 检查目标项目是否已存在 `CLAUDE.md`、`GEMINI.md`
- [ ] 若已存在，先合并，不直接覆盖
- [ ] 确认 `AGENTS.md` 保留模板核心契约：`Available skills`、`How to use skills`、`ai_deliverables Delivery Contract`
- [ ] 确认 `skills/` 已完整复制
- [ ] 确认 spec-driven 扩展 skills 已存在：`quality-gate-workflow`、`security-workflow`、`adr-workflow`、`migration-workflow`
- [ ] 阅读 `skills/general-ai-rd-workflow/references/project-conventions.md`
- [ ] 在目标项目里补充目录职责、命名规范、测试命令、发布约束

## 已有项目首次接入必补项

- [ ] 先让 AI 熟悉项目结构、关键目录和技术栈
- [ ] 先让 AI 在保留模板核心契约的前提下优化项目根目录 `AGENTS.md`，再进入日常开发对话
- [ ] 再让 AI 对齐 `CLAUDE.md`、`GEMINI.md` 与 `AGENTS.md`
- [ ] 确认 `AGENTS.md` 已写入项目自己的目录规范、构建命令、测试命令和发布规则
- [ ] 确认项目专属规则写在 `Project-Specific Rules` 或清晰的项目扩展章节
- [ ] 确认 `CLAUDE.md`、`GEMINI.md` 仅保留工具差异，不复制大段共享规则
- [ ] 确认模板规则没有覆盖项目原有的禁改目录、敏感配置和团队约束

## 建议补充项

- [ ] 在 `AGENTS.md` 中加入目标项目专属术语
- [ ] 在 `project-conventions.md` 中写清楚关键模块边界
- [ ] 在 `delivery-artifacts.md` 中改成团队习惯的交付物格式
- [ ] 为常用 skill 增加 examples、schemas 或 tests
- [ ] 明确哪些目录、文件、环境配置禁止 AI 直接修改

## 首次验证建议

- [ ] 让 AI 仅做一次 spec 或 plan 任务，先验证路由是否正常
- [ ] 确认 AI 会先产出 `00_requirements.md`、`01_design.md`、`02_tasks.md`、`03_plan.md`，再等待确认
- [ ] 确认 AI 会维护 `traceability_matrix.md`
- [ ] 确认 AI 能读取项目自己的 `README.md`、构建文件与相关代码
- [ ] 确认 AI 不会把模板约束错误覆盖到目标项目现有规则上

## 推荐试运行指令

已有项目首次接入建议先运行：

```text
先熟悉一下项目结构、技术栈、构建测试方式和现有规范，然后帮我初始化这一套 AI 协作入口：以 AGENTS.md 作为公共规则主文件，再根据当前项目补齐或优化 CLAUDE.md 和 GEMINI.md，确保后续整个项目可以稳定进行聊天对话式编程。注意：AGENTS.md 里的 Available skills、How to use skills、ai_deliverables Delivery Contract 是模板核心契约，必须保留，不要删除、缩写或弱化；项目专属规则请追加到 Project-Specific Rules 或清晰的项目扩展章节。先给我计划和合并策略，确认后再改文件。
```

如果需要更多版本，可直接参考 [first-init-prompts.md](first-init-prompts.md)。

完成上述适配后，再运行：

```text
请按 general-ai-rd-workflow 先分析这个需求，并生成需求规格、技术设计、任务拆解、执行计划和追踪矩阵，等我确认后再改代码。
```

```text
请使用 plan-workflow 评估这个需求的文件改动范围和风险点。
```
