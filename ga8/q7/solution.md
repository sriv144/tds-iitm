# Question 7 - Pre-commit Hooks + CI Gate: ruff

## Final answer to submit

Submit exactly:

```text
ruff 0.4.4|https://github.com/sriv144/tds-ruff-ci-ga8-q7/actions/runs/25281775792
```

Repository:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7
```

Pull request:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7/pull/1
```

Successful PR workflow run:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7/actions/runs/25281775792
```

## What this question is asking

This assignment asks us to prove that Python code quality checks work in two places:

1. Locally, before code is committed, using `pre-commit`.
2. On GitHub, before code is merged, using GitHub Actions CI.

The tool used for both layers is:

```text
ruff 0.4.4
```

Think of it like two gates:

```text
pre-commit = gate on your laptop
CI = gate on GitHub
```

If bad code slips past one gate, the other gate can still catch it.

## Ask AI answers

### What is ruff?

`ruff` is a fast Python linter and formatter written in Rust.

It can replace several older Python tools:

```text
flake8 = linting
isort = import sorting
black = formatting
```

Ruff became popular because it is much faster and can do many checks with one tool.

### How do pre-commit hooks work?

Pre-commit hooks run automatically before Git creates a commit.

For example, when you type:

```bash
git commit -m "Add code"
```

pre-commit can run checks like:

```text
ruff
ruff-format
trailing-whitespace
check-yaml
```

If a hook fails, the commit stops. If a hook auto-fixes a file, you usually need to review the change, run `git add`, and commit again.

### Local pre-commit vs CI checks

Local pre-commit runs on your machine before you push.

CI checks run on GitHub after you open or update a pull request.

Use both because:

```text
pre-commit catches mistakes early
CI proves the checks pass in a clean shared environment
```

CI is especially important because someone can skip local hooks using:

```bash
git commit --no-verify
```

## Files created

Local folder:

```text
C:\Users\sriva\OneDrive\Documents\TDS\ga8\q7\tds-ruff-ci-ga8-q7
```

Important files:

```text
main.py
analysis.py
.pre-commit-config.yaml
.github/workflows/ruff-ci.yml
```

## .pre-commit-config.yaml

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.4.4
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]
      - id: ruff-format

  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-merge-conflict
```

The important hooks for the grader are:

```text
ruff
ruff-format
```

## .github/workflows/ruff-ci.yml

```yaml
name: ruff-ci

on: [pull_request]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install ruff 0.4.4
        run: pip install ruff==0.4.4

      - name: Run ruff check and format
        run: ruff check . && ruff format --check .
```

This satisfies the grader because it:

```text
runs on pull_request
installs ruff==0.4.4
runs ruff check .
runs ruff format --check .
has a successful step with ruff in the step name
```

## ELI15 step-by-step solution

### Step 1: Create a public GitHub repository

I created:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7
```

The repository is public so the grader can inspect the workflow run.

### Step 2: Add a small Python file

The repo has `main.py`:

```python
def main() -> None:
    print("ruff ci demo")


if __name__ == "__main__":
    main()
```

This gives the repository some normal Python content.

### Step 3: Add pre-commit hooks

I added `.pre-commit-config.yaml`.

This file tells pre-commit:

```text
Run ruff.
Run ruff-format.
Remove trailing whitespace.
Fix missing final newlines.
Check YAML.
Check merge conflicts.
```

Then I installed the local Git hook:

```powershell
python -m pre_commit install
```

### Step 4: Add the GitHub Actions CI gate

I added:

```text
.github/workflows/ruff-ci.yml
```

This workflow runs whenever a pull request is opened or updated.

Its main check is:

```bash
ruff check . && ruff format --check .
```

### Step 5: Create a feature branch

I created:

```text
feature/add-analysis
```

Command:

```bash
git checkout -b feature/add-analysis
```

### Step 6: Add bad code first

I added `analysis.py` with deliberate lint violations, including unused imports and an unused variable.

That first PR workflow failed, which proved CI was actually checking the code.

Failed run:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7/actions/runs/25281763085
```

### Step 7: Fix the code

Final `analysis.py`:

```python
def analyze() -> str:
    message = "analysis ready"
    return message


if __name__ == "__main__":
    print(analyze())
```

Then I ran:

```powershell
python -m pre_commit run --all-files
```

Local result:

```text
ruff.....................................................................Passed
ruff-format..............................................................Passed
trim trailing whitespace.................................................Passed
fix end of files.........................................................Passed
check yaml...............................................................Passed
check for merge conflicts................................................Passed
```

### Step 8: Push the fix

I pushed the fixed code to the same branch:

```bash
git push
```

GitHub Actions ran again on the pull request.

### Step 9: Confirm CI passed

The successful PR workflow run is:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7/actions/runs/25281775792
```

It has:

```text
event = pull_request
status = completed
conclusion = success
workflow = ruff-ci
```

The log includes:

```text
pip install ruff==0.4.4
ruff check . && ruff format --check .
All checks passed!
2 files already formatted
```

### Step 10: Submit

The required format is:

```text
ruff_version|passing_workflow_run_url
```

So submit:

```text
ruff 0.4.4|https://github.com/sriv144/tds-ruff-ci-ga8-q7/actions/runs/25281775792
```

## Common mistakes to avoid

Do not submit the failed workflow run. Submit the successful PR workflow run.

Do not use a `push` workflow only. The grader expects `pull_request` or `pull_request_target`.

Do not install a different Ruff version. Use `ruff==0.4.4`.

Do not forget `ruff-format` in `.pre-commit-config.yaml`.

Do not write only the PR URL. The grader asks for the workflow run URL.

Do not forget the pipe character `|` between the Ruff version and the run URL.

## Verification

Ruff version:

```text
ruff 0.4.4
```

Successful workflow:

```text
https://github.com/sriv144/tds-ruff-ci-ga8-q7/actions/runs/25281775792
```

PR status check:

```text
lint = SUCCESS
```
