# Usage Examples

This document demonstrates how to use the workflows in your daily development once the templates are onboarded into your project.

## Prerequisites

- You have copied `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `agents/`, and `skills/` from the `template/` folder into the root directory of your target project.
- You have merged `AGENTS.md` while keeping the template's core contracts.
- You have optimized `CLAUDE.md` and `GEMINI.md` to align with the shared rules.
- You have completed the initial onboarding adaptation (using the prompts in [first-init-prompts.md](first-init-prompts.md)).

## Example 0: First Prompt After Onboarding

If your project already has existing codebase and frameworks, send this prompt as the first message before requesting feature code:

```text
Familiarize yourself with the project structure, tech stack, build/test commands, and existing conventions. Then help me initialize the AI collaboration entry points: set AGENTS.md as the primary shared rules file, and optimize CLAUDE.md and GEMINI.md accordingly to ensure stable coding conversations. Note that the template's core contracts (Available skills, How to use skills, and ai_deliverables Delivery Contract in AGENTS.md) must be preserved. Add project-specific conventions to the Project-Specific Rules section. Give me your plan and file merging strategy first, and wait for my confirmation before editing any files.
```

When to use:
- The project is an existing codebase (not starting from scratch).
- The project already has established folder layouts, build pipelines, and tools.
- You want to configure the AI constraints before starting code implementation.

The goal is to complete "project adaptation" first instead of immediately writing feature code.

If you prefer different phrasing, copy alternative prompts from [first-init-prompts.md](first-init-prompts.md).

## Example 1: Full-Cycle Feature Development

```text
Follow the general-ai-rd-workflow to implement the procurement order management feature, including:
- Create procurement order API
- Query procurement order list
- Update order status
- Basic business rule validation

Please generate the requirements spec, technical design, task breakdown, implementation plan, and traceability matrix first. Wait for my confirmation before writing any code.
```

## Example 2: Requirements Analysis (Spec) Only

```text
Use the spec-workflow to analyze the impact of this requirement:
"We need to add real-time vehicle tracking to shipment management,
integrating GPS coordinates and showing paths on the map."
```

## Example 3: Task Planning (Plan) Only

```text
Use the plan-workflow to break down the "User Permission Management Refactoring" task:
- Assess current RBAC implementation
- Plan modification steps
- Identify potential risks
- Provide the file changes checklist
```

## Example 4: Implementing Code According to Plan

```text
Use the code-workflow to implement the following code:
Based on the approved plan in ai_deliverables/20240324_153000_procurement_order/03_plan.md,
implement the procurement order codebase:
1. ProcurementOrderController
2. ProcurementOrderService
3. ProcurementOrderDO Entity
4. Basic CRUD database operations
```

## Example 5: Code Review

```text
Use the review-workflow to inspect the shipment status update feature I just wrote:
- Verify concurrent safety
- Check transaction boundaries
- Assess performance overheads
- Identify potential security risks
```

## Example 6: Test Case Design

```text
Use the test-workflow to generate test cases for the procurement order feature:
- Unit tests
- Integration tests
- Boundary conditions
- Exception handling scenarios
```

## Example 7: Release/Rollout Documentation

```text
Use the ops-workflow to generate release documentation for the procurement order feature:
- Release notes
- Database migration script
- Environment configuration changes
- Rollback plan
- Recommended monitoring metrics
```

## Example 8: Quality Gate Verification

```text
Use the quality-gate-workflow to check the quality gate status for this procurement order change:
- Verify the build passes
- Ensure unit and integration tests succeed
- Check for test coverage regressions
- Inspect for blocking static analysis warnings
- Confirm if the code is ready for release
```

## Example 9: Security & Compliance Check

```text
Use the security-workflow to inspect the changes:
- Verify no secrets or credentials are hardcoded
- Identify package dependencies and licensing risks
- Verify access control and authentication boundaries
- Ensure logs do not leak PII (Personally Identifiable Information)
```

## Example 10: Architecture Decision Record (ADR)

```text
Use the adr-workflow to document our decision:
"We are implementing the procurement order status transitions using a state machine."
Record background, alternatives considered, decision details, and subsequent constraints.
```

## Example 11: Migration & Compatibility Plan

```text
Use the migration-workflow to draft a migration plan for upgrading the order status field. Cover historical database records migration, canary deployment strategy, verification, and rollback processes.
```

## Recommended Starting Path

For new projects, you can start with a minor task to verify that templates are working correctly:

```text
Use the plan-workflow to analyze the file changes required for "Adding user login audit logging".
```

For existing repositories, always run the adaptation flow (Prompt Adaptation -> Align `AGENTS.md` -> Adapt `CLAUDE.md`/`GEMINI.md`) first before starting feature development.
