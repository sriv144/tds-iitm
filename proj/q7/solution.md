# Question 7: Pre-commit Hooks + CI Gate with ruff

## Final submission

```text
ruff 0.4.4|https://github.com/sriv144/tds-ruff-ci-q7/actions/runs/24728912248
```

## ELI15 step-by-step solution

1. Create a public GitHub repository.

   The grader needs to inspect the repo and workflow run, so the repo must be public.

2. Add a small Python file.

   I added `main.py` so the repository has Python code for ruff to check.

3. Add `.pre-commit-config.yaml`.

   This file tells `pre-commit` which checks to run locally before a commit.

   It includes:

   - `ruff`: finds Python lint problems
   - `ruff-format`: formats Python code
   - `trailing-whitespace`: removes spaces at the end of lines
   - `end-of-file-fixer`: makes sure files end correctly
   - `check-yaml`: checks YAML syntax
   - `check-merge-conflict`: catches leftover Git conflict markers

4. Pin ruff's hook version.

   The assignment requires:

   ```text
   rev: v0.4.4
   ```

5. Add the GitHub Actions workflow.

   I added `.github/workflows/ruff-ci.yml`.

   It runs only on pull requests:

   ```yaml
   on: [pull_request]
   ```

6. Pin the CI ruff version.

   The workflow installs:

   ```bash
   pip install ruff==0.4.4
   ```

7. Make CI run both checks.

   The workflow runs:

   ```bash
   ruff check . && ruff format --check .
   ```

   This means the pull request only passes if ruff finds no lint errors and formatting is already correct.

8. Create a feature branch with bad code.

   I created `feature/add-analysis` and first added `analysis.py` with deliberate problems, so the PR workflow would fail.

9. Fix the code and push again.

   I fixed the ruff violations in the same PR branch and pushed again.

10. Submit the ruff version and successful PR workflow run URL.

   Format:

   ```text
   ruff 0.4.4|https://github.com/OWNER/REPO/actions/runs/RUN_ID
   ```

## Ask AI notes

- `ruff` is a very fast Python linter and formatter written in Rust. It can replace many common tools such as flake8, isort, and black for most everyday linting and formatting workflows.
- A pre-commit hook runs before a commit is created. If a hook fails, the commit stops so the developer can fix the problem first.
- Local pre-commit hooks catch mistakes before code leaves your laptop. CI checks catch mistakes on GitHub, which protects the shared repository even if someone forgets to run hooks locally.
