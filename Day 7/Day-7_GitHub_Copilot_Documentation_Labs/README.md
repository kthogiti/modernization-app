# Day-7 – GitHub Copilot Documentation & Engineering Governance Labs

A complete, runnable collection of seven hands-on labs for the GitHub Copilot for Developers course.

## Labs

| Folder | Lab | Main outcome |
|---|---|---|
| `01_documentation_audit` | Repository documentation audit | Prioritised audit and remediation plan |
| `02_python_docstrings` | Python docstrings and rendered reference | Documented Python module and pdoc HTML |
| `03_readme_quickstart` | README generation and fresh setup | Working service quickstart |
| `04_openapi_swagger` | OpenAPI and Swagger UI | Running API, OpenAPI JSON, validation |
| `05_git_commits_pull_requests` | Commits and PRs | Git history, PR template, PR description |
| `06_ai_code_review` | AI review and human triage | Findings, triage, human review |
| `07_adrs_docs_as_code` | ADRs, Mermaid and MkDocs | Decision records and documentation site |

## Prerequisites

- Python 3.11+ (Python 3.12 recommended)
- VS Code
- Git
- GitHub account
- GitHub Copilot access for Copilot-assisted steps
- Internet access for installing Python packages and pushing to GitHub

## Recommended VS Code extensions

Install from Extensions (`Ctrl+Shift+X`):

1. **GitHub Copilot** (`GitHub.copilot`) – inline code assistance.
2. **GitHub Copilot Chat** (`GitHub.copilot-chat`) – chat, Agent mode where available, code review assistance.
3. **Python** (`ms-python.python`) – Python interpreter and debugging.
4. **Pylance** (`ms-python.vscode-pylance`) – Python language support.
5. **GitHub Pull Requests** (`GitHub.vscode-pull-request-github`) – create, inspect and review PRs from VS Code.
6. **Markdown All in One** (`yzhang.markdown-all-in-one`) – Markdown authoring.
7. **Markdown Preview Mermaid Support** (`bierner.markdown-mermaid`) – Mermaid preview in Markdown.
8. **YAML** (`redhat.vscode-yaml`) – YAML validation, useful for OpenAPI and MkDocs.
9. **REST Client** (`humao.rest-client`) – run `.http` API requests from VS Code (optional).

Extension availability and Copilot UI can change by version/account. If a command or mode is not shown, use the GitHub website workflow documented in the lab.

## How to use the labs

1. Extract the ZIP.
2. Open the extracted root folder in VS Code.
3. Read the relevant lab's `GUIDE.md`.
4. Create a virtual environment in that lab folder.
5. Install its `requirements.txt`.
6. Run the baseline commands before using Copilot.
7. Copy prompts from `prompts/` into Copilot Chat.
8. Review generated changes; do not accept blindly.
9. Run the validation commands.
10. Complete the lab's evidence checklist.

The labs contain complete starter implementations and expected documentation artifacts. Prompts ask Copilot to inspect, improve or generate artifacts. Generated outputs are not pre-filled where the learning objective is to create them.

## GitHub repository strategy

Labs 05 and 06 are designed to be pushed to separate GitHub repositories or branches. You can also create a single course repository and use one branch per lab.

Recommended:
- Repository 1: `copilot-day7-documentation-labs` (all labs)
- Branch: `feature/day7-documentation`
- Branch: `feature/day7-ai-review`

Never push secrets, `.env` files, access tokens, private customer data or production credentials.

## Common Python setup (Windows PowerShell)

```powershell
cd <lab-folder>
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use:
```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -q
```

## Responsible Copilot workflow

- Give Copilot the relevant files and constraints.
- Ask it to inspect before modifying.
- Ask for a plan before broad changes.
- Review diffs in Source Control.
- Run tests and inspect generated documentation.
- Treat AI findings as hypotheses until verified.
- Keep a human accountable for review, merge and release.
