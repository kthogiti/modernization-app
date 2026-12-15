# Common VS Code and Python Setup

## 1. Install and verify tools

In VS Code, install/enable:
- Python extension (Microsoft)
- GitHub Copilot
- GitHub Copilot Chat

In a terminal:
```bash
python --version
python -m pip --version
```

## 2. Open the correct workspace

Use **File → Open Folder** and select one individual demo folder.
This helps Python imports, tests, and workspace context resolve correctly.

## 3. Create an environment

Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## 4. Use Copilot Chat

Open Copilot Chat from the VS Code activity bar or the Chat menu.
The keyboard shortcut may vary by VS Code keymap and configuration.

Use the prompt files included with each demo. For multi-file tasks, attach only
the relevant files/folders using the Chat context picker or supported `#` references.
Do not assume every workspace file is automatically included in every request.

## 5. Review before applying

- Inspect the proposed diff.
- Check imports and function signatures.
- Run the application.
- Run `python -m pytest -q`.
- Do not accept broad unrelated changes.
