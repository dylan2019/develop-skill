# AI CoDev Specification Templates (develop-skill)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Version: v1.0.0](https://img.shields.io/badge/Version-v1.0.0-blue.svg)

[中文版 README](README.zh-CN.md)

This repository maintains a set of reusable templates for AI-driven collaborative development. Based on a spec-driven structure, it aims to establish a complete delivery lifecycle including requirements, design, task tracking, quality gates, and security compliance.

## Directory Structure

```text
template/
  AGENTS.md
  CLAUDE.md
  GEMINI.md
  agents/
  skills/
docs/
  install.md
  first-init-prompts.md
  checklist.md
  examples.md
  zh-CN/
    ... (Chinese Documentation)
README.md
README.zh-CN.md
```

## Core Delivery Package

Implementation tasks will create a dedicated task folder under the target project root:

```text
ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/
```

Standard deliverables include:

- `00_requirements.md`
- `01_design.md`
- `02_tasks.md`
- `03_plan.md`
- `04_test_cases.md`
- `05_api_or_usage_doc.md`
- `traceability_matrix.md`

Optional deliverables (enabled based on task risk and scope):

- `06_review.md`
- `07_quality_gate.md`
- `08_security_compliance.md`
- `09_release_note.md`
- `10_rollback_note.md`
- `11_adr.md`
- `12_migration_plan.md`

## Recommended Usage Path

1. Read the installation guide: [docs/install.md](docs/install.md)
2. Follow the initialization prompts: [docs/first-init-prompts.md](docs/first-init-prompts.md)
3. Run the onboarding checklist: [docs/checklist.md](docs/checklist.md)
4. Reference the usage examples: [docs/examples.md](docs/examples.md)

## Local Git Hook Auto-Validation

To ensure the integrity of the deliverables structure when deploying to target repositories, it is highly recommended to configure a Git pre-commit hook. Cross-platform installer scripts are provided:

* **macOS / Linux**:
  ```bash
  sh ./bin/install-hook.sh
  ```
* **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\bin\install-hook.ps1
  ```

Once installed, running `git commit` will automatically invoke the [verify-deliverables.py](template/bin/verify-deliverables.py) validator script to check your latest deliverables.

## Development & Testing

To verify the validator script logic locally, run the Python unit tests (no external dependencies required):

```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Core Principles

- Do not copy the entire template repository into your business projects.
- Copy only the contents of the [template](template) folder into the root directory of your target projects.
- The [docs](docs) folder is for templates repository documentation and reference only.
- If the target project already has similar configuration files, merge them instead of overwriting them.

## License

This project is open source under the [MIT License](LICENSE).
