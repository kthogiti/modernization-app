# Day-7 GitHub Copilot – TODO-First Practical Labs

**Rule: TODO → Inspect → Prompt → Generate → Review → Validate → Commit.**

This rebuilt package intentionally does not provide completed Copilot-generated deliverables at the beginning. Participants must execute the supplied prompts in VS Code to generate documentation, reports, PR descriptions, review outputs, ADRs and architecture diagrams. Starter code contains TODO markers where learners must ask Copilot to complete the task.

## Labs
1. `01_documentation_audit` – generate audit and prioritised plan.
2. `02_python_docstrings` – generate docstrings and render pdoc HTML.
3. `03_readme_quickstart` – generate README and verify with a fresh participant.
4. `04_openapi_swagger` – generate OpenAPI metadata, publish Swagger UI and validate.
5. `05_git_commits_pull_requests` – GitHub repository, commits and manual/VS Code PRs.
6. `06_ai_code_review` – generate AI review, triage and human review.
7. `07_adrs_docs_as_code` – generate two ADRs and Mermaid architecture diagram; build MkDocs.

## Prerequisites
- Python 3.11+ (3.12 recommended), Git, VS Code, GitHub account.
- GitHub Copilot and Copilot Chat access for prompt-driven steps.

## Recommended VS Code extensions
- GitHub Copilot (`GitHub.copilot`)
- GitHub Copilot Chat (`GitHub.copilot-chat`)
- Python (`ms-python.python`) and Pylance (`ms-python.vscode-pylance`)
- GitHub Pull Requests (`GitHub.vscode-pull-request-github`)
- Markdown All in One (`yzhang.markdown-all-in-one`)
- Markdown Preview Mermaid Support (`bierner.markdown-mermaid`)
- YAML (`redhat.vscode-yaml`)
- REST Client (`humao.rest-client`, optional)

Install from Extensions (`Ctrl+Shift+X`). Features vary by version and account; use GitHub.com as fallback for PR creation.

## Python setup (Windows PowerShell)
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Lab procedure
Read each `GUIDE.md`; complete TODOs in order; run baseline tests; execute only the specified prompt; inspect Copilot's diff; run tests/renderers; record evidence. Never claim a command passed unless it was actually run. Never commit secrets, tokens, `.env` files or private customer data.


