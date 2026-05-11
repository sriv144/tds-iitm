# ELI15 q2: Git Security Fix (Reverting .env Commit)

This file walks through the exact actions to keep secrets out of Git history and to clean up the `q-git-revert-env` project once an accidental `.env` commit is detected.

1. **Start from the downloaded repo**
   * Unzip `q-git-revert-env.zip` into `q-git-revert-env/q-git-revert-env`, then run `git status` to confirm you are on `main` with the original history (check `git log --oneline`).

2. **Spot the bad commit**
   * Run `git log --oneline -- .env` to find when `.env` was added—the oldest hash in that list is the one that leaked secrets.

3. **Erase `.env` from every snapshot**
   * Rewrite history with:
     ```
     git filter-branch --force --index-filter "git rm --cached --ignore-unmatch .env" --prune-empty -- --all
     ```
   * Immediately clean the leftovers:
     ```
     rm -rf .git/refs/original
     git reflog expire --expire=now --all
     git gc --prune=now --aggressive
     ```
   * This makes Git forget that `.env` ever existed.

4. **Verify the purge**
   * `git log -- .env` should now print nothing, and `git ls-files | Select-String "\.env"` must return no results.
   * If `.env` reappears, the rewrite didn’t complete—repeat the filter/clean steps.

5. **Protect the future**
   * Create a `.gitignore` that lists `.env` plus any caches (see README for a sample). With `.env` ignored, `git add .` will skip it next time.
   * Add a `.env.example` containing placeholder secrets that match `app.py` (`DATABASE_URL`, `JWT_SECRET`, `PORT`).

6. **Document the fix**
   * Commit `.gitignore` and `.env.example` so history shows the intentional protection step (use a message such as “Add ignore rule and env template”).

7. **Push to your GitHub repo**
   * Use your GitHub CLI login to create or point to a repo (e.g., `gh repo create git-security-fix-2026 --public --source=. --remote=origin`).
   * Force-push the rewritten history so the remote matches your clean `main`: `git push --force origin main`.

8. **Prove it to the reviewer**
   * Submit the GitHub URL where you pushed the cleaned repo. Mention that `.env` was removed via history rewrite and that `.env.example` now documents the required secrets.
   * If the assignment checker complains about a 403/ rate limit, remind them the repo is public and that they should retry after a few minutes or pass a GitHub token to the verification service.

Running through these steps shows you can identify the leaked secrets, delete them from every commit, and keep future commits safe. Once `git log -- .env` stays empty and `.gitignore` ignores the file, your repo is safe to share again.
