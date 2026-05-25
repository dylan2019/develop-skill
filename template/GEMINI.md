# Gemini / Antigravity Entry

This repository uses `AGENTS.md` as the shared rules source.

When working in Gemini-style tools or Antigravity:

- Read `AGENTS.md` first and treat it as the primary shared project rules file.
- Use this file only for tool-native entry compatibility and small tool-specific adjustments.
- Follow only the skills declared in `AGENTS.md`.
- For existing projects being initialized for the first time, first familiarize yourself with the project structure, README, build and test commands, release constraints, and protected files before normal task execution.
- Help optimize `AGENTS.md` before large-scale implementation work, but preserve the template core contracts and put project-specific additions under `Project-Specific Rules`.

If both `GEMINI.md` and `AGENTS.md` are present:

- Keep shared process constraints, planning rules, and delivery requirements in `AGENTS.md`.
- Keep `GEMINI.md` thin to reduce rule drift.

If a task involves file changes:

- First create a plan artifact under `ai_deliverables/`.
- Select the appropriate workflow tier (LITE / STANDARD / ADVANCED) based on task complexity.
- Summarize the plan and wait for explicit user confirmation before modifying files.
- Use the delivery contract in `AGENTS.md`: LITE requires `02`, `03`, `04`, and `traceability_matrix.md`; STANDARD requires all 7 core files (`00`-`05` + matrix); ADVANCED requires STANDARD plus review, quality, and security checks.
- If changes add or modify configurations, explicitly document them in the configuration sections of the design/usage documents.
- After implementation, list the updated `ai_deliverables` file paths, the workflow mode used, and clearly state executed tests or why they were not run.

Suggested first-time initialization prompt for an existing project:

```text
先熟悉一下项目结构和现有规范，然后帮我初始化 Antigravity / Gemini 侧入口：以 AGENTS.md 作为共享规则主文件，再根据当前项目补齐或优化 GEMINI.md。AGENTS.md 必须保留模板核心契约，包括 Available skills、How to use skills、ai_deliverables Delivery Contract；项目专属规则追加到 Project-Specific Rules。先给我计划和合并策略，确认后再改文件。
```
