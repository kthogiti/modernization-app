# Lab 03 – README Generation and Fresh Participant Quickstart

1. Install requirements and run `pytest -q`.
2. Start `uvicorn src.main:app --reload`; inspect `/docs`, `/health` and `/payments`; stop server.
3. Execute `prompts/generate_readme.prompt.md` in Copilot Chat. Ask Copilot to replace the TODO README with a complete README based on actual files.
4. Review commands, endpoint paths, schemas, status codes and examples.
5. Execute `prompts/review_readme.prompt.md`; correct evidence-backed errors.
6. Ask a peer to use a clean copy/fresh environment and follow only README.
7. Record actual outcomes in `FRESH_SETUP_VERIFICATION_TEMPLATE.md`; do not mark untested steps as passed.

Windows setup:
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.main:app --reload
```
In another terminal: `curl.exe http://127.0.0.1:8000/health`

Acceptance: fresh setup, install, startup, Swagger, valid/invalid requests and tests all work as documented.
