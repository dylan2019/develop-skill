# Standard Dialogue Templates for First-Time Initialization

This document provides copy-pasteable prompts to onboard this template into a new or existing project.

## Usage Principles

- Copy the `template/` folder to the target project root directory before starting the conversation.
- The goal of initialization is to customize the shared rules to match the current project, not just placing the files in the repository.
- You must preserve the core template contracts in `AGENTS.md`: `Available skills`, `How to use skills`, and `ai_deliverables Delivery Contract`.
- Add project-specific rules to the `Project-Specific Rules` section instead of overwriting the entire file with a brief abstract.
- Ensure the AI presents an implementation plan and obtains your explicit confirmation before changing any files.

## Scenario 1: Existing Projects (Standard Version - Recommended)

This is the recommended prompt for most existing repositories:

```text
Familiarize yourself with the project structure, tech stack, build/test commands, and existing conventions. Then help me initialize the AI collaboration entry points: set AGENTS.md as the primary shared rules file, and optimize CLAUDE.md and GEMINI.md accordingly to ensure stable coding conversations. Note that the template's core contracts (Available skills, How to use skills, and ai_deliverables Delivery Contract in AGENTS.md) must be preserved. Add project-specific conventions to the Project-Specific Rules section. Give me your plan and file merging strategy first, and wait for my confirmation before editing any files.
```

When to use:
- The project already has business code and an established directory structure.
- The project has specific constraints regarding build, test, release, or code review.
- You want to align the AI rules before initiating feature development.

## Scenario 2: Existing Projects (Emphasizing Preserving Existing Rules)

Use this version if the project already has a rich set of engineering conventions:

```text
Familiarize yourself with the current project structure, README, build/test commands, release strategies, and existing constraints. Then help me initialize this set of AI collaboration rules. Make sure to preserve the project's existing guidelines and avoid overwriting them with template rules. Keep the template's core contracts in AGENTS.md (Available skills, How to use skills, and ai_deliverables Delivery Contract). Append project-specific conventions to the Project-Specific Rules section, and keep CLAUDE.md and GEMINI as thin wrappers. Give me your plan and merging strategy first, and wait for my confirmation before modifying any files.
```

## Scenario 3: New Projects Initialization

Use this lighter version for newly initialized repositories:

```text
Initialize the AI collaboration entry points based on the current project directory and tech stack: set AGENTS.md as the primary shared rules file, and configure CLAUDE.md and GEMINI.md as needed. You must keep the template's core contracts in AGENTS.md (Available skills, How to use skills, and ai_deliverables Delivery Contract) and append project-specific rules to the Project-Specific Rules section. Help me organize the folder structure responsibilities, naming conventions, build/test commands, and deployment constraints. Give me your plan and file merging strategy first, and wait for my confirmation before modifying any files.
```

## Scenario 4: Initialize Claude-Side Entry Only

```text
Familiarize yourself with the project structure and existing conventions. Then help me initialize the Claude entry point: set AGENTS.md as the primary shared rules file and optimize CLAUDE.md for this repository. Keep the template's core contracts in AGENTS.md (Available skills, How to use skills, and ai_deliverables Delivery Contract) and append project-specific conventions to the Project-Specific Rules section. Give me your plan and merging strategy first, and wait for my confirmation before editing any files.
```

## Scenario 5: Initialize Antigravity / Gemini-Side Entry Only

```text
Familiarize yourself with the project structure and existing conventions. Then help me initialize the Antigravity/Gemini entry point: set AGENTS.md as the primary shared rules file and optimize GEMINI.md for this repository. Keep the template's core contracts in AGENTS.md (Available skills, How to use skills, and ai_deliverables Delivery Contract) and append project-specific conventions to the Project-Specific Rules section. Give me your plan and merging strategy first, and wait for my confirmation before editing any files.
```

## Recommended AI Actions in Onboarding Phase

During initialization, the AI should:
- Read `README.md`, build configuration files, key source directories, and test setups.
- Identify the project's tech stack, naming conventions, directory boundaries, and protected files.
- Keep the template's core contracts intact, and append project conventions to `AGENTS.md`.
- Confirm that the spec-driven deliverables structure (requirements, design, tasks, plan, test cases, api/usage docs, and traceability matrix) is ready.
- Verify that quality gates, security compliance, ADRs, and migration workflows can be triggered as needed.
- Keep `CLAUDE.md` and `GEMINI.md` as thin adapters.
- Flag any files or configurations that are strictly read-only.

## Completion Criteria

- `AGENTS.md` contains the template core contracts and details the project rules.
- `CLAUDE.md` and `GEMINI.md` are aligned with `AGENTS.md`.
- The deliverables contract enforces the spec-driven file set (`00_requirements.md` to `05_api_or_usage_doc.md` along with `traceability_matrix.md`).
- The initialization conversation concludes with a clear plan, confirmation points, and a merge strategy.
- Future coding prompts follow the "plan first, confirm, then implement" lifecycle.
