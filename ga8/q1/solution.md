# Question 1 - GitHub Actions: Secret Hash Chain

## Final answer to submit

Submit exactly:

```text
https://github.com/sriv144/tds-secret-hash-chain-9a491bc4/actions/runs/25280658249|f3e0fe70e1
```

The repository is public:

```text
https://github.com/sriv144/tds-secret-hash-chain-9a491bc4
```

The successful GitHub Actions run is:

```text
https://github.com/sriv144/tds-secret-hash-chain-9a491bc4/actions/runs/25280658249
```

The verify hash is:

```text
f3e0fe70e1
```

## What this question is asking

This assignment checks whether you know how to use a GitHub Actions secret safely.

Think of the secret like a password. We do not put the password directly inside the code. Instead, we save it in GitHub's secret storage as `MY_SECRET`. Then the GitHub Actions workflow reads it privately, combines it with the fixed text `github-verified`, calculates a SHA-256 hash, and uploads the short hash as proof.

The grader does not need to see the secret. It only checks that the public hash matches the secret assigned to you.

## Ask AI answers

### Why is it dangerous to hardcode credentials in source code?

Hardcoding credentials means writing secrets like passwords, API keys, tokens, or private keys directly inside your code files.

This is dangerous because code is often copied, pushed to GitHub, shared with teammates, backed up, or accidentally made public. If a real credential leaks, someone could use it to access your account, steal data, spend money on cloud services, delete resources, or impersonate you.

The safe habit is: code goes in files, secrets go in secret managers.

### How do GitHub Actions secrets work?

GitHub Actions secrets are encrypted values stored in your repository settings. A workflow can read them using syntax like:

```yaml
${{ secrets.MY_SECRET }}
```

If a workflow tries to print the secret directly in logs, GitHub usually masks it as:

```text
***
```

But you should still avoid printing secrets. Masking is a safety net, not a reason to be careless.

### Repository secrets vs environment secrets

A repository secret belongs to one repository. Any workflow in that repository can use it, depending on the workflow permissions.

An environment secret belongs to a named environment, such as `production` or `staging`. Environment secrets are useful when you want extra protection, such as required approvals before a deployment job can access production credentials.

For this assignment, a repository secret is enough because the instructions specifically say to create `MY_SECRET` under repository Actions secrets.

## ELI15 step-by-step solution

### Step 1: Create a public GitHub repository

I created this public repository:

```text
https://github.com/sriv144/tds-secret-hash-chain-9a491bc4
```

Public is important because the grader must be able to open the workflow run URL.

### Step 2: Add the secret in GitHub

In GitHub, go to:

```text
Repository -> Settings -> Secrets and variables -> Actions -> New repository secret
```

Create a secret with this name:

```text
MY_SECRET
```

For the value, use the unique secret given in the assignment portal. Do not put that value in your code or commit it to GitHub.

### Step 3: Create the workflow file

Create this file in the repository:

```text
.github/workflows/hash-chain.yml
```

Use this workflow:

```yaml
name: Secret Hash Chain

on:
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - name: marker-9a491bc4
        run: echo "marker=9a491bc4"

      - name: Compute hash chain
        env:
          MY_SECRET: ${{ secrets.MY_SECRET }}
        run: |
          VERIFY_HASH=$(echo -n "${MY_SECRET}github-verified" | sha256sum | cut -c1-10)
          echo "Verify hash: ${VERIFY_HASH}"
          echo "${VERIFY_HASH}" > verify_hash.txt

      - name: Upload artifact
        uses: actions/upload-artifact@v4
        with:
          name: verify-hash-9a491bc4
          path: verify_hash.txt
```

### Step 4: Understand what the hash command does

This line is the main part:

```bash
VERIFY_HASH=$(echo -n "${MY_SECRET}github-verified" | sha256sum | cut -c1-10)
```

It does four things:

1. Takes the secret from `MY_SECRET`.
2. Adds the text `github-verified` immediately after it.
3. Calculates the SHA-256 hash.
4. Keeps only the first 10 characters.

So the full idea is:

```text
sha256(secret + "github-verified") first 10 characters
```

For this assignment, the result is:

```text
f3e0fe70e1
```

### Step 5: Trigger the workflow

The workflow runs automatically when the workflow file is pushed to the `main` branch.

It can also be run manually from:

```text
Repository -> Actions -> Secret Hash Chain -> Run workflow
```

### Step 6: Check the run

The completed successful run is:

```text
https://github.com/sriv144/tds-secret-hash-chain-9a491bc4/actions/runs/25280658249
```

It passed with status:

```text
completed + success
```

### Step 7: Check the artifact

The workflow uploaded an artifact named:

```text
verify-hash-9a491bc4
```

Inside the artifact, the file `verify_hash.txt` contains:

```text
f3e0fe70e1
```

The artifact has non-zero size, so the grader can verify it exists.

### Step 8: Submit

The required format is:

```text
workflow_run_url|verify_hash
```

So submit:

```text
https://github.com/sriv144/tds-secret-hash-chain-9a491bc4/actions/runs/25280658249|f3e0fe70e1
```

## Common mistakes to avoid

Do not put the secret directly in `hash-chain.yml`.

Do not name the secret something other than `MY_SECRET`.

Do not forget the marker `9a491bc4`.

Do not forget the artifact name `verify-hash-9a491bc4`.

Do not make the repository private before grading is complete.

Do not submit only the hash. Submit the run URL, then a pipe character `|`, then the hash.
