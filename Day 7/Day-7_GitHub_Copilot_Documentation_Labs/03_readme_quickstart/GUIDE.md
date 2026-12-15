# Lab 03 – README and Fresh-Participant Quickstart

## Objective
Produce a README that a participant who has never opened the repository can follow end-to-end.

## Step-by-step

1. Open this folder in VS Code.
2. Read `src/main.py`, `requirements.txt` and `tests/`.
3. Run baseline tests: `pytest -q`.
4. Start the app: `uvicorn src.main:app --reload`.
5. Open `http://127.0.0.1:8000/docs`; test `GET /health` and `POST /payments`.
6. Stop the server with `Ctrl+C`.
7. Paste `prompts/generate_readme.prompt.md` into Copilot Chat.
8. Ask Copilot to inspect actual files and create a complete root `README.md`.
9. Paste `prompts/review_readme.prompt.md` and correct any unsupported commands or claims.
10. Give the repository to a peer or use a clean clone/fresh directory. Follow README without verbal help.
11. Record any missing assumptions and update README.
12. Run the commands exactly as written in README.

## Fresh setup (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn src.main:app --reload
```

In another terminal:
```powershell
curl.exe http://127.0.0.1:8000/health
```

## Fresh-participant acceptance criteria
- A clean environment can install dependencies.
- App starts with documented command.
- Health endpoint responds.
- Swagger page opens.
- Valid payment request succeeds.
- Invalid payment request returns a documented error.
- Test command works.

Do not say a command was tested unless a participant actually ran it.
