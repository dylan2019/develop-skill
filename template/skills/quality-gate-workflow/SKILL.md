---
name: quality-gate-workflow
description: "Generic quality gate workflow for any repository. Use for defining and checking build, tests, coverage, static analysis, compatibility, and release readiness criteria."
---

# Quality Gate Workflow

用于质量门禁层，目标是把“能不能交付/发布”变成可检查、可记录的结论。

## Use When

- 用户要定义发布前准入条件
- 用户要检查构建、测试、覆盖率、静态检查或兼容性
- 实施完成后需要形成质量门禁报告
- CI 失败、测试失败或覆盖率下降需要分析

## Core Tags

优先使用这些标签之一：

- `quality_define_gate`
- `quality_run_build`
- `quality_run_tests`
- `quality_check_coverage`
- `quality_run_static_analysis`
- `quality_check_compatibility`
- `quality_generate_gate_report`

## Detailed Contract

输出或落盘内容必须覆盖：

1. `门禁范围`：本次改动、检查对象、环境限制。
2. `门禁项`：构建、单测、集成测试、静态检查、覆盖率、兼容性、文档完整性。
3. `通过标准`：项目已有阈值优先；没有阈值时说明建议阈值。
4. `实际执行`：命令、结果、日志摘要。
5. `未执行项`：原因、风险、建议补测方式。
6. `阻塞项`：必须修复才能交付的问题。
7. `结论`：通过、条件通过、失败、未完整验证。

如果任务已有 `ai_deliverables` 交付目录，必须写入同目录 `07_quality_gate.md`。

## Common Stack Command Matrix (主流技术栈质量检查命令表)

AI 必须优先使用项目已声明的构建与测试脚本；若项目未提供且无 CI 脚本参考，在验证各语言栈的门禁指标时推荐运行以下标准命令：

| 技术栈 | 构建/编译 (Build) | 静态检查 (Lint/Static Check) | 单元测试 (Unit Test) | 覆盖率检查 (Coverage) |
| --- | --- | --- | --- | --- |
| **Node.js (JS/TS)** | `npm run build` 或 `yarn build` | `npm run lint` (ESLint) / `npx tsc --noEmit` | `npm test` 或 `npx jest` / `npx vitest` | `npm run coverage` 或 `npx jest --coverage` |
| **Java (Maven/Gradle)** | `mvn clean compile` / `./gradlew compileJava` | `mvn checkstyle:check` / `./gradlew checkstyleMain` | `mvn test` / `./gradlew test` | `mvn jacoco:report` / `./gradlew jacocoTestReport` |
| **.NET (C#)** | `dotnet build` | `dotnet format --verify-no-changes` / `dotnet-format` | `dotnet test` | `dotnet test /p:CollectCoverage=true` |
| **Python** | `python -m compileall .` | `flake8 .` / `pylint **/*.py` / `mypy .` | `pytest` 或 `python -m unittest` | `coverage run -m pytest && coverage report` |
| **Go** | `go build ./...` | `golangci-lint run` / `go vet ./...` | `go test ./...` | `go test -coverprofile=coverage.out ./...` |
| **Rust** | `cargo build` | `cargo clippy -- -D warnings` / `cargo fmt --check` | `cargo test` | `cargo tarpaulin` / `cargo llvm-cov` |

## Guardrails

- 不臆造执行结果；因缺少本地工具、SDK 或环境无法运行时，必须显式标注“未执行”，并说明具体依赖缺失原因，切勿伪造命令输出。
- 优先沿用项目现有的 CI 配置（如 `.github/workflows/`、`GitLab-ci.yml`）中声明的命令和参数。
- 不把“编译成功”或“静态检查成功”等同于“质量门禁通过”，测试通过率和覆盖率校验必须有独立的测试结果支撑。
