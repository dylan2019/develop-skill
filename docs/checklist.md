# Initial Adaptation Checklist

After copying the `template/` folder contents into your target project, we recommend following this checklist to complete your initial onboarding.

Recommended reading path:
1. [install.md](install.md)
2. [first-init-prompts.md](first-init-prompts.md)
3. [checklist.md](checklist.md)

## 1. Project Type Assessment

- [ ] **New Project**: You can start customizing rules directly from the default template contents.
- [ ] **Existing Project**: Adapt the rules to the project structure first. Do not use the default template text directly without customization.

## 2. Mandatory Checklist Items

- [ ] Check if the target project already has an `AGENTS.md` file.
- [ ] If it exists, merge the rules instead of overwriting the file.
- [ ] Check if the target project already has `CLAUDE.md` or `GEMINI.md` files.
- [ ] If they exist, merge them instead of overwriting them.
- [ ] Confirm that `AGENTS.md` preserves the core template contracts: `Available skills`, `How to use skills`, and `ai_deliverables Delivery Contract`.
- [ ] Confirm that the `skills/` directory is fully copied.
- [ ] Confirm that spec-driven extended skills exist: `quality-gate-workflow`, `security-workflow`, `adr-workflow`, and `migration-workflow`.
- [ ] Read `skills/general-ai-rd-workflow/references/project-conventions.md`.
- [ ] Add directory definitions, naming conventions, test commands, and release rules to the project-specific rules in `AGENTS.md`.

## 3. Mandatory Items for Existing Projects

- [ ] Let the AI read the project structure, main directories, and tech stack first.
- [ ] Guide the AI to optimize `AGENTS.md` based on your project conventions before starting feature development.
- [ ] Align the tool-native `CLAUDE.md` and `GEMINI.md` configurations with `AGENTS.md`.
- [ ] Ensure that `AGENTS.md` records your project's build, test, and release commands.
- [ ] Confirm that all project-specific customizations are located in the `Project-Specific Rules` section (or a clear extension chapter).
- [ ] Verify that `CLAUDE.md` and `GEMINI.md` only contain tool-specific settings rather than duplicating the entire rule set.
- [ ] Confirm that default template rules do not override the project's restricted folders, sensitive configs, or team agreements.

## 4. Recommended Checklist Items

- [ ] Add project-specific glossary and business terms to `AGENTS.md`.
- [ ] Document module boundaries and architecture layers in `project-conventions.md`.
- [ ] Customize the deliverables templates in `delivery-artifacts.md` to match your team's preferences.
- [ ] Add code examples, validation schemas, or tests for frequently used skills.
- [ ] Clearly specify directories, files, or configs that the AI must not modify.

## 5. First Verification Checkpoints

- [ ] Ask the AI to perform a single requirements analysis (spec) or planning task to verify routing.
- [ ] Verify that the AI generates `00_requirements.md`, `01_design.md`, `02_tasks.md`, and `03_plan.md` first, then waits for your explicit confirmation.
- [ ] Confirm that the AI maintains the `traceability_matrix.md` correctly.
- [ ] Verify that the AI reads your project's `README.md`, build configurations, and relevant code.
- [ ] Confirm that the AI does not overwrite the project's existing rules with default template constraints.

## 6. Recommended Test Prompts

For onboarding existing projects, run the following adaptation prompt first:

```text
Familiarize yourself with the project structure, tech stack, build/test commands, and existing conventions. Then help me initialize the AI collaboration entry points: set AGENTS.md as the primary shared rules file, and optimize CLAUDE.md and GEMINI.md accordingly to ensure stable coding conversations. Note that the template's core contracts (Available skills, How to use skills, and ai_deliverables Delivery Contract in AGENTS.md) must be preserved. Add project-specific conventions to the Project-Specific Rules section. Give me your plan and file merging strategy first, and wait for my confirmation before editing any files.
```

Refer to [first-init-prompts.md](first-init-prompts.md) for more prompt versions.

Once the rules are initialized, test a standard feature development flow:

```text
Follow the general-ai-rd-workflow to analyze this feature request, and generate requirements, design, tasks, plan, and a traceability matrix. Wait for my confirmation before implementing any code.
```

```text
Use the plan-workflow to assess the file changes and risk areas for this feature.
```
