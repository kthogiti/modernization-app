# Lab 05 – Git Commits, Branches and Pull Requests

## Objective
Practise Git operations in VS Code, create commits with meaningful messages, and raise a PR manually and with Copilot assistance.

## Part A – Initialise and publish a repository

1. Open this lab folder in VS Code.
2. Open Source Control (`Ctrl+Shift+G`).
3. If not already a Git repository, choose **Initialize Repository**.
4. Review `.gitignore`; ensure `.venv`, caches and `.env` are excluded.
5. Stage files selectively using the `+` beside each file, or stage all after reviewing.
6. Enter a clear initial message, e.g. `chore: add day 7 pull request lab`.
7. Select **Commit**.
8. In the Source Control view choose **Publish Branch** / **Publish to GitHub** if available. Sign in and create a private or public repository as appropriate.
9. Alternative terminal:
   ```bash
   git init
   git add .
   git commit -m "chore: add day 7 pull request lab"
   git branch -M main
   git remote add origin https://github.com/<YOUR-USER>/copilot-day7-pr-lab.git
   git push -u origin main
   ```

## Part B – Create a feature branch

VS Code: click current branch name in the status bar → **Create new branch** → `feature/add-payment-validation`.

Terminal alternative:
```bash
git switch -c feature/add-payment-validation
```

## Part C – Make a change and commit

1. Open `src/payment_rules.py`.
2. Review the existing implementation.
3. Use Copilot prompt `prompts/commit_message.prompt.md` to inspect the diff and propose a Conventional Commit.
4. Make the documented change: add a new supported rule or improve its tests; do not change unrelated files.
5. Run `pytest -q`.
6. Review Source Control diff line by line.
7. Stage only intended files.
8. Commit with a verified message, e.g. `feat(rules): add supported payment category`.
9. Push the branch using **Publish Branch** or `git push -u origin feature/add-payment-validation`.

## Part D – Raise PR manually on GitHub.com

1. Open the repository on GitHub.com.
2. Select **Compare & pull request** for the pushed branch, or open **Pull requests → New pull request**.
3. Set base to `main` and compare to `feature/add-payment-validation`.
4. Enter a specific title.
5. Copy the generated `PR_DESCRIPTION.md` into the description.
6. Check changed files and CI status.
7. Select **Create pull request**.
8. Do not merge until review and required checks are complete.

## Part E – Raise PR using GitHub Copilot (assisted, not autonomous)

1. In VS Code open the GitHub Pull Requests extension view.
2. Sign in to GitHub if prompted.
3. Ensure the feature branch is pushed.
4. Use the extension's **Create Pull Request** action if available.
5. Use Copilot Chat prompt `prompts/pr_description.prompt.md` to draft the title and body from the actual branch diff.
6. Verify all statements, tests, risks and changed-file descriptions.
7. Paste the verified text into the PR creation form and submit.
8. If the extension does not expose PR creation in your version, create the PR on GitHub.com. Copilot helps draft content; it does not guarantee that it can submit the PR in every VS Code/account configuration.

## Part F – Peer assessment

Ask a peer to review only the PR description first. Can they understand why, what, how tested, risks and reviewer focus? Then ask them to inspect code.

## Useful Git commands

```bash
git status
git diff
git diff --staged
git log --oneline -5
git branch --show-current
git push
```

## Safety
Never commit secrets or credentials. Do not force-push shared branches without coordination. A Copilot-generated commit message or PR body must be checked against the actual diff.
