# Installation & Migration Guide

This repository is organized into a `template/ + docs/` structure:

- `template/`: The minimal runtime template files to be copied into your target business project.
- `docs/`: Repository documentation for users (do not copy this to your business project).

Recommended reading path:

1. [install.md](install.md)
2. [first-init-prompts.md](first-init-prompts.md)
3. [checklist.md](checklist.md)
4. [examples.md](examples.md)

## Two Onboarding Scenarios

### Scenario 1: New Projects

This applies when:
- You have just created a new repository and don't have stable business code or established engineering constraints yet.
- You want to use this template directly as the baseline rules for AI collaboration.

For these projects, you can copy the default contents of the `template/` folder and use them as-is, then gradually add specific rules as your project grows.

### Scenario 2: Existing Projects (First-Time Onboarding)

This applies when:
- Your project already has an underlying framework, established directories, build pipelines, and release rules.
- This is the first time you are copying the AI CoDev templates into your repository.

For existing projects, it is **not recommended** to use the default template without local customization. The proper onboarding path is:
1. Let the AI model familiarize itself with your current project structure, folder responsibilities, build commands, and constraints.
2. Ask the AI to help optimize the `AGENTS.md` file in the root of the project to match your project rules.
3. Align the tool-native entry files (such as `CLAUDE.md`, `GEMINI.md`) with the optimized rules.
4. Keep the template's core contracts intact, and append project-specific rules to the `Project-Specific Rules` section to serve as the baseline for future coding chats.

## Recommended Migration Flow

Copy the contents of the `template/` folder into the root directory of your target business project:

```text
template/
  AGENTS.md
  CLAUDE.md
  GEMINI.md
  agents/
  skills/
```

After copying, your target project root directory structure should include:

```text
<target-project>/
  AGENTS.md
  CLAUDE.md
  GEMINI.md
  agents/
  skills/
```

Description of files:
- `AGENTS.md`: The primary shared rules configuration file.
- `CLAUDE.md`: Native entry file for Claude and Claude Code compatibility.
- `GEMINI.md`: Native entry file for Antigravity and Gemini-style coding agents.
- `agents/` & `skills/`: The underlying agent prompts and workflow skill assets.

## Onboarding New Projects

New projects can copy files as shown above and use them directly. 

Once copied, it is highly recommended to fill in:
- Directory structure and module responsibilities
- Naming conventions and coding styles
- Build and test execution commands
- Release and rollback constraints
- Restricted directories, files, or environment configurations that AI should not modify

## Onboarding Existing Projects

When onboarding an existing project, copy the `template/` files in the same way, but do not stop there. 

We recommend sending this initialization prompt as the very first message to the AI:

```text
Familiarize yourself with the project structure, tech stack, build/test commands, and existing conventions. Then help me initialize the AI collaboration entry points: set AGENTS.md as the primary shared rules file, and optimize CLAUDE.md and GEMINI.md accordingly to ensure stable coding conversations. Note that the template's core contracts (Available skills, How to use skills, and ai_deliverables Delivery Contract in AGENTS.md) must be preserved. Add project-specific conventions to the Project-Specific Rules section. Give me your plan and file merging strategy first, and wait for my confirmation before editing any files.
```

More copy-pasteable prompts are available in: [first-init-prompts.md](first-init-prompts.md)

The goal of this initialization conversation is to perform environment adaptation:
- Identify the project's tech stack, directory boundaries, and build commands.
- Keep core template contracts while appending project conventions to the project rules section.
- Sync tool-native config files with the primary `AGENTS.md` rules.
- Prevent default templates from overwriting existing project conventions.
- Lay a solid foundation for the requirements / design / tasks / plan / code / review / test / quality / ops delivery pipeline.

## Merge Principles

If the target project already has an `AGENTS.md` file, do not overwrite it directly. Instead, merge the following core items:
- The `Available skills` section.
- Skill routing rules.
- The "plan first, confirm, then implement" execution constraint.
- The `ai_deliverables Delivery Contract`.
- The `Project-Specific Rules` section.
- Declarations for spec-driven extended skills: `quality-gate-workflow`, `security-workflow`, `adr-workflow`, `migration-workflow`.

If the target project already has a `CLAUDE.md` or `GEMINI.md` file, do not overwrite it. Keep existing tool-specific settings, and consolidate shared rules into `AGENTS.md`.

If the target project does not have `AGENTS.md` yet, do not summarize the template core rules into a short abstract during initialization. Keep the template core sections intact, and write target project tech stack details, directory boundaries, and commands into the `Project-Specific Rules` section.

Ensure that the target project's existing rules are prioritized:
- Directory structure specifications
- Build and test commands
- Deployment and release processes
- Restricted files, secrets, or environment configurations

## What NOT to Copy

Do not copy the following files from the template repository into your business projects:
- The `docs/` folder
- The root `README.md` file
- Any past task folders inside `ai_deliverables/`

## Completion Criteria for Existing Projects

A successful onboarding meets the following criteria:
- The AI has read the project's existing `README.md`, build files, and key directories.
- The root `AGENTS.md` contains the template's core contracts and lists the project's specific conventions.
- `CLAUDE.md` and `GEMINI.md` are aligned with the optimized `AGENTS.md`.
- Coding chats are tailored to the project context instead of relying on default templates.
- The AI consistently waits for your confirmation on plans before modifying code files.

## Migration Successful Checkpoints

- The AI recognizes and reads the target project's `AGENTS.md`.
- The AI tool reads its respective native entry file.
- The `skills/` directory structure is complete.
- Directory conventions, test commands, and release rules have been added.
- The AI can generate requirements, design, tasks, and plans before implementing code (e.g., via `general-ai-rd-workflow`).

## Next Steps

- Initiate the conversation using the prompts in [first-init-prompts.md](first-init-prompts.md).
- Verify the setup against the checkpoints in [checklist.md](checklist.md).
- Follow the workflow examples in [examples.md](examples.md) for daily development.
