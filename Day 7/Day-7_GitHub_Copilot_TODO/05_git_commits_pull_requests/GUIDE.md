# Lab 05 – GitHub Repo, Commits and Pull Requests

## Extensions
Install GitHub Copilot, GitHub Copilot Chat and GitHub Pull Requests (`GitHub.vscode-pull-request-github`). Sign in to GitHub in VS Code.

## Step 1 – Create and connect repo
1. Go to https://github.com/new; create `copilot-day7-pr-lab`.
2. Open this lab folder in VS Code.
3. Source Control → Initialize Repository.
4. Review `.gitignore`; never commit `.venv`, `.env`, tokens or credentials.
5. Stage files and commit `chore: add day 7 PR lab`.
6. Add remote and push:
```bash
git branch -M main
git remote add origin https://github.com/<OWNER>/<REPO>.git
git push -u origin main
```

## Step 2 – TODO feature and branch
1. Create branch `feature/payment-validation` from status-bar branch menu.
2. Inspect `src/payment_rules.py`.
3. Execute `prompts/implement_feature.prompt.md`. Copilot first proposes a rule; learner confirms before code/test generation.
4. Run `pytest -q`, inspect diff.

## Step 3 – Commit using VS Code
1. Stage only intended files in Source Control.
2. Execute `prompts/commit_message.prompt.md`.
3. Verify Conventional Commit proposal against diff.
4. Enter message and click Commit.
5. Push/Publish Branch.

## Step 4 – Generate PR body
Execute `prompts/pr_description.prompt.md`; Copilot creates `PR_DESCRIPTION.md` from actual branch diff and test evidence. Review all claims.

## Step 5 – Raise PR manually
GitHub.com → Pull requests → New pull request → base `main`, compare feature branch → paste verified title/body → inspect files/checks → Create pull request → request peer review.

## Step 6 – Raise PR from VS Code
Open GitHub Pull Requests extension view → Create Pull Request (if available) → select base/compare → use verified Copilot draft → submit. If unavailable in installed version/account, use GitHub.com.

Copilot drafts PR text; it does not guarantee submission. Never merge before required checks and human review.
