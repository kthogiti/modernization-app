# GitHub Workflow – VS Code, Manual PR and Copilot-Assisted PR

This guide applies to Labs 05 and 06 and can be reused for other labs.

## 1. Install and sign in

1. Install Git from https://git-scm.com/.
2. Install VS Code from https://code.visualstudio.com/.
3. Install extensions:
   - GitHub Pull Requests (`GitHub.vscode-pull-request-github`)
   - GitHub Copilot (`GitHub.copilot`)
   - GitHub Copilot Chat (`GitHub.copilot-chat`)
4. Open VS Code Accounts menu and sign in to GitHub.
5. Confirm you have permission to create repositories and push branches.

## 2. Create repository on GitHub.com

1. Go to https://github.com/new.
2. Enter repository name, e.g. `copilot-day7-documentation-labs`.
3. Choose Public or Private.
4. For an existing local folder, do not initialise with README/license if you want to push the local history directly.
5. Select Create repository.

## 3. Connect local project

Open VS Code terminal in the project folder:

```bash
git init
git add .
git commit -m "chore: add day 7 documentation labs"
git branch -M main
git remote add origin https://github.com/<OWNER>/<REPO>.git
git push -u origin main
```

Replace `<OWNER>` and `<REPO>` with actual values. Never paste a personal access token into source files or prompts.

## 4. Create feature branch in VS Code

- Click branch name in bottom status bar.
- Choose Create new branch.
- Enter `feature/<short-purpose>`.
- Make changes and inspect Source Control diff.
- Stage selected files.
- Commit with a meaningful message.
- Push/Publish Branch.

Terminal equivalent:
```bash
git switch -c feature/documentation-improvements
git status
git diff
git add README.md docs/
git commit -m "docs: improve project documentation"
git push -u origin feature/documentation-improvements
```

## 5. Raise a PR manually on GitHub.com

1. Open the repository.
2. Click Pull requests → New pull request.
3. Base: `main`; compare: your feature branch.
4. Enter title and verified PR body.
5. Inspect Files changed and checks.
6. Click Create pull request.
7. Request a peer review.
8. Resolve comments, push follow-up commits and merge only after approval and required checks.

## 6. Raise a PR from VS Code

1. Open the GitHub Pull Requests extension view.
2. Sign in and choose the repository.
3. Push your feature branch.
4. Choose Create Pull Request, if available in the installed extension version.
5. Select base and compare branches.
6. Paste the Copilot-drafted, human-verified title/body.
7. Submit the PR from the extension.

If the command is unavailable, use GitHub.com. Extension commands and Copilot PR integrations can vary by version, repository policy and account entitlement.

## 7. Use Copilot to prepare PR content

Open Copilot Chat and provide:
- base branch
- feature branch
- actual diff
- commit history
- test output

Use the lab's `pr_description.prompt.md`. Copilot drafts content; a developer verifies and submits it. Do not assume a prompt alone creates a PR.

## 8. Request AI review

On GitHub.com, open the PR and use the available Copilot code-review option if enabled for the account/repository. Alternatively, in VS Code Copilot Chat, attach the changed files and ask for review using Lab 06's prompt.

Review feature availability and organization policy. AI review is advisory; human reviewers remain responsible for decisions.

## 9. Commit and PR quality checklist

- [ ] Branch name communicates purpose.
- [ ] Diff contains only intended changes.
- [ ] Commit messages describe actual changes.
- [ ] Tests were run and results are accurate.
- [ ] PR explains context, implementation and risk.
- [ ] No secrets or sensitive data committed.
- [ ] Reviewer has enough information to assess the change.
- [ ] Required human approval and checks completed.
