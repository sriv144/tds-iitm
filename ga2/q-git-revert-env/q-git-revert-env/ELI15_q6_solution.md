# ELI15 q6: Create a GitHub Action

This guide walks through creating a GitHub Action that runs on `main`, includes your email in a step name, and proves the workflow triggered.

1. **Understand the goal.** We need a workflow in `.github/workflows` that runs for pushes to `main` and includes one step whose `name` literally contains `23f3001415@ds.study.iitm.ac.in` (so the checker knows it is yours).
2. **Create the workflow folder.** If `.github/workflows` does not exist yet, make those directories so GitHub can find YAML files under them.
3. **Write the YAML file.** The file should look like:
   ```yaml
   name: Timeout Audit
   on:
     push:
       branches: ["main"]
     workflow_dispatch: {}

   jobs:
     demo:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout
           uses: actions/checkout@v4

         - name: 23f3001415@ds.study.iitm.ac.in
           run: echo "Thank you for checking the action."
   ```
   The `workflow_dispatch` block lets you manually trigger the workflow if you need to rerun it.
4. **Commit and push the workflow.** `git add .github/workflows/q6.yml` and commit the change. When you push to GitHub (`git push`), GitHub automatically queues the workflow because it is defined for `main` pushes.
5. **Confirm the run completed.** Visit `https://github.com/23f3001415/git-security-action-2026/actions` (or the Actions tab) and look for the most recent `Timeout Audit` run. It should say `Success`, and you can click into it to see the step named `23f3001415@ds.study.iitm.ac.in` executed.
6. **Share the repo URL.** The repo is `https://github.com/23f3001415/git-security-action-2026`. That’s the URL you submit so the instructors can read the workflow and see the successful action run.

Following these steps means you created the required GitHub Action, triggered it with a push, and proved everything worked so question 6 is complete.
