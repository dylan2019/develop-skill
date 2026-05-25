# Contributing to AI CoDev Specification Templates

Thank you for your interest in contributing to our project! We welcome contributions to improve the workflows, validation scripts, documentation, and language support.

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## How Can I Contribute?

### Reporting Bugs

- Check the existing issues to ensure the bug hasn't already been reported.
- If it hasn't, open a new issue using our [Bug Report Template](.github/ISSUE_TEMPLATE/bug_report.md).
- Provide a clear and concise description of the bug, including steps to reproduce it and details about your development environment (OS, Python version, editor/IDE).

### Suggesting Enhancements

- Open a new issue using our [Feature Request Template](.github/ISSUE_TEMPLATE/feature_request.md).
- Describe the feature you would like to see, why it is useful, and how it fits into the core project goals.

### Pull Requests

1. **Fork the Repository**: Clone the repository and create your branch from `master`.
2. **Make Your Changes**:
   - Ensure your code adheres to standard conventions.
   - Keep templates clear, concise, and structured.
3. **Write and Run Tests**:
   - If you modify the validation script, make sure to add or update corresponding unit tests in `tests/test_verify_deliverables.py`.
   - Run the unit tests locally to make sure everything passes:
     ```bash
     python -m unittest discover -s tests -p "test_*.py"
     ```
4. **Submit the PR**:
   - Open a PR against the `master` branch.
   - Fill out our [PR Template](.github/pull_request_template.md).
   - Ensure the CI build/tests pass.

## Style Guide

- **Markdown**: Use GitHub Flavored Markdown (GFM). Keep lines reasonably wrapped for readability.
- **Python**: Follow PEP 8 style guidelines. Ensure the validator script remains zero-dependency (using only the Python standard library).
