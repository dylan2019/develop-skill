# AI 对话式研发模板 (develop-skill)

[English README](README.md)

这个仓库维护一套可复用的 AI 协作研发模板。当前采用 spec-driven 结构，目标是把 AI 对话式研发固化为“需求规格 + 技术设计 + 任务追踪 + 质量门禁 + 安全合规”的完整交付链路。

## 当前结构

```text
template/
  AGENTS.md
  CLAUDE.md
  GEMINI.md
  agents/
  skills/
docs/
  zh-CN/
    install.md
    first-init-prompts.md
    checklist.md
    examples.md
README.md
README.zh-CN.md
```

## 核心交付包

实施类任务会在目标项目中创建：

```text
ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/
```

标准交付文件包括：

- `00_requirements.md`
- `01_design.md`
- `02_tasks.md`
- `03_plan.md`
- `04_test_cases.md`
- `05_api_or_usage_doc.md`
- `traceability_matrix.md`

可按任务需要补充：

- `06_review.md`
- `07_quality_gate.md`
- `08_security_compliance.md`
- `09_release_note.md`
- `10_rollback_note.md`
- `11_adr.md`
- `12_migration_plan.md`

## 推荐使用

1. 阅读 [docs/zh-CN/install.md](docs/zh-CN/install.md)
2. 参考 [docs/zh-CN/first-init-prompts.md](docs/zh-CN/first-init-prompts.md) 完成首次初始化
3. 用 [docs/zh-CN/checklist.md](docs/zh-CN/checklist.md) 做落地检查
4. 参考 [docs/zh-CN/examples.md](docs/zh-CN/examples.md) 进入日常需求分析、规划和实施

## 本地 Git Hook 自动校验

为保证向目标项目交付时文件结构的完整性，推荐在目标项目中配置 Git pre-commit 钩子。本仓库提供了快捷配置脚本：

* **macOS / Linux**:
  ```bash
  sh ./bin/install-hook.sh
  ```
* **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\bin\install-hook.ps1
  ```

配置后，每次执行 `git commit` 时都会自动触发 [verify-deliverables.py](template/bin/verify-deliverables.py) 脚本对最新的交付物进行校验。

## 开发与测试

为了验证校验逻辑，可以执行本地的 Python 单元测试（无需安装第三方依赖）：

```bash
python -m unittest discover -s tests -p "test_*.py"
```

## 使用原则

- 不要把整个仓库直接复制进业务项目。
- 只复制 [template](template) 下的内容到目标项目根目录。
- [docs](docs) 用于安装说明、初始化提示词、检查清单和示例。
- 如果目标项目已有同类文件，应合并规则而不是直接覆盖。

## 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。
