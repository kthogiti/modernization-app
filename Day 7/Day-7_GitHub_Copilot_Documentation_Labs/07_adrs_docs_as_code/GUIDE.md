# Lab 07 – ADRs, Mermaid Architecture and Docs-as-Code

## Objective
Document two real engineering decisions and build a version-controlled documentation website.

## Step-by-step

1. Open this folder in VS Code.
2. Inspect `src/main.py`, tests, requirements and `DECISION_CONTEXT.md`.
3. Create/activate venv; install requirements.
4. Paste `prompts/create_adrs.prompt.md` into Copilot Chat.
5. Review both ADRs. Do not claim rejected alternatives were formally evaluated unless the context supports that.
6. Paste `prompts/architecture_diagram.prompt.md`.
7. Review the Mermaid diagram against actual imports, calls and runtime structure.
8. Create `docs/index.md` and `mkdocs.yml` (starter versions supplied).
9. Run `mkdocs serve`; open `http://127.0.0.1:8000`.
10. Run `mkdocs build --strict`.
11. Commit ADRs, diagram and docs with source changes in the same PR where practical.
12. Ask a peer to review the decision rationale and diagram.

## Mermaid preview
Install **Markdown Preview Mermaid Support** (`bierner.markdown-mermaid`). Open a `.md` file and use `Ctrl+Shift+V` for preview.

## Docs-as-Code principles
- Documentation is versioned in Git.
- Documentation changes are reviewed in PRs.
- Links and site build are validated.
- ADRs are append-only historical records; supersede rather than silently rewrite accepted decisions.
- Code changes that alter interfaces or architecture trigger doc updates.

## Acceptance
- [ ] Two evidence-based ADRs exist.
- [ ] Status and consequences are explicit.
- [ ] Mermaid diagram renders and matches code.
- [ ] MkDocs local server works.
- [ ] `mkdocs build --strict` succeeds.
- [ ] Docs changes are committed and reviewed.
