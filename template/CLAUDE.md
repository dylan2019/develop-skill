# Claude Entry

This repository uses `AGENTS.md` as the shared rules source.

When working in Claude or Claude Code:

- Read `AGENTS.md` first and treat it as the primary shared project rules file.
- Follow only the skills declared in `AGENTS.md`.
- For existing projects being initialized for the first time, first familiarize yourself with the project structure, README, build and test commands, release constraints, and protected files before normal task execution.
- Help optimize `AGENTS.md` before large-scale implementation work, but preserve the template core contracts and put project-specific additions under `Project-Specific Rules`.
- Keep Claude-specific guidance in this file minimal; shared workflow, planning, testing, and documentation rules belong in `AGENTS.md`.

If a task involves file changes:

- First create a plan artifact under `ai_deliverables/`.
- Select the appropriate workflow tier (LITE / STANDARD / ADVANCED) based on task complexity.
- Summarize the plan and wait for explicit user confirmation before modifying files.
- Use the delivery contract in `AGENTS.md`: LITE requires `02`, `03`, `04`, and `traceability_matrix.md`; STANDARD requires all 7 core files (`00`-`05` + matrix); ADVANCED requires STANDARD plus review, quality, and security checks.
- If changes add or modify configurations, explicitly document them in the configuration sections of the design/usage documents.
- After implementation, list the updated `ai_deliverables` file paths, the workflow mode used, and clearly state executed tests or why they were not run.

Suggested first-time initialization prompt for an existing project:

```text
先熟悉一下项目结构、技术栈、构建测试方式和现有规范，然后帮我初始化 Claude 侧入口：以 AGENTS.md 作为共享规则主文件，再根据当前项目补齐或优化 CLAUDE.md。AGENTS.md 必须保留模板核心契约，包括 Available skills、How to use skills、ai_deliverables Delivery Contract；项目专属规则追加到 Project-Specific Rules。先给我计划和合并策略，确认后再改文件。
```
