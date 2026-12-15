# GitHub Workflow – Repository, Commits and PRs

## Extensions
Install GitHub Copilot, GitHub Copilot Chat and GitHub Pull Requests. Sign in to GitHub in VS Code.

## Create repository
1. Go to https://github.com/new and create an empty repo.
2. Open local lab folder in VS Code.
3. Source Control → Initialize Repository.
4. Review `.gitignore`; never commit `.venv`, `.env`, tokens or credentials.
5. Stage and commit initial files.
6. Connect remote and push:
```bash
git branch -M main
git remote add origin https://github.com/<OWNER>/<REPO>.git
git push -u origin main
```

## Branch and commits
Create branch from status bar → Create new branch. Make TODO-driven changes, inspect diff, stage selected files, execute Copilot commit-message prompt, verify message, commit and push:
```bash
git switch -c feature/<purpose>
git status
git diff
git add <specific-files>
git commit -m "docs: update project documentation"
git push -u origin feature/<purpose>
```

## Manual PR
GitHub.com → repository → Pull requests → New pull request → base `main`, compare feature branch → paste verified Copilot-generated PR_DESCRIPTION.md → inspect files/checks → Create pull request → request peer review.

## PR from VS Code
Open GitHub Pull Requests view → Create Pull Request if available → choose base/compare → use verified Copilot title/body → submit. If command is unavailable, use GitHub.com.

## Important distinction
Copilot Chat drafts commit messages and PR descriptions. The GitHub Pull Requests extension supplies PR workflow UI. A prompt alone does not guarantee a PR is submitted. Feature availability depends on extension version, account and organization policy.

## AI review
Use GitHub Copilot review if enabled for repository/account, or attach changed files in Copilot Chat and run Lab 06 review prompt. Human reviewers remain accountable for approval and merge.
