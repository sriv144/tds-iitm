# Question 1: GitHub Actions Secret Hash Chain

## Final submission

```text
https://github.com/sriv144/tds-secret-hash-chain-q1/actions/runs/24726128000|f3e0fe70e1
```

## ELI15 step-by-step solution

1. Create a public GitHub repository.

   The autograder must be able to open the repository and inspect the GitHub Actions run, so the repository cannot be private.

2. Add the secret in GitHub, not in code.

   Go to `Settings -> Secrets and variables -> Actions -> New repository secret`.

   Use:

   - Name: `MY_SECRET`
   - Value: the secret given in the assignment

   This matters because secrets should not be written into files. If a password or token is committed, anyone who sees the repository history may be able to misuse it.

3. Add the workflow file at `.github/workflows/hash-chain.yml`.

   The workflow must run on `push` and `workflow_dispatch`, read `secrets.MY_SECRET`, add the fixed text `github-verified`, compute a SHA-256 hash, and keep only the first 10 lowercase hex characters.

4. Include the required marker.

   The step named `marker-9a491bc4` proves to the grader that this is the correct assignment workflow.

5. Upload the hash as an artifact.

   The file `verify_hash.txt` is uploaded as an artifact named `verify-hash-9a491bc4`. The grader checks that this artifact exists and is not empty.

6. Trigger the workflow.

   Push to the `main` branch or manually run the workflow from the GitHub Actions page.

7. Wait for the run to finish successfully.

   The run URL must point to a completed successful run.

8. Submit this exact format:

   ```text
   https://github.com/OWNER/REPO/actions/runs/RUN_ID|verify_hash
   ```

## Workflow used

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

## Ask AI notes

- Hardcoding credentials is dangerous because source code can be copied, logged, cached, forked, or leaked. Real-world consequences include account takeover, cloud bills, database leaks, and needing to rotate every exposed secret.
- GitHub Actions secrets are encrypted values stored by GitHub and injected into workflows only when referenced. If a workflow tries to print a secret, GitHub usually masks the exact secret value in logs with `***`.
- Repository secrets are available to workflows in one repository. Environment secrets are attached to a named GitHub environment and can have extra protection rules, such as required reviewers before the secret is released to a job.
