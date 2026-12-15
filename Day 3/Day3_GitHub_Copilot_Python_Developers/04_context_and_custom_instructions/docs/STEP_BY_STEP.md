# Demo 04 — Context Optimisation and Custom Instructions

## Goal
Configure reusable repository-wide and path-specific coding instructions, then
verify whether Copilot uses them.

## Steps

1. Open this folder as the VS Code workspace.
2. Inspect `.github/copilot-instructions.md`.
3. Inspect `.github/instructions/python-tests.instructions.md`.
4. Open Copilot Chat and submit Prompt A.
5. Inspect the response's References/context area where available.
6. Submit Prompt B and ask Copilot to update tests.
7. Submit Prompt C and attach only the named files using the context picker or
   supported file references.
8. Review the proposed diff and run:
   ```bash
   python -m pip install -r requirements.txt
   python -m pytest -q
   ```

## Important notes
- Repository instruction discovery and supported instruction formats can vary
  with the VS Code/Copilot version and chat mode. Confirm the active documentation
  for your installed version.
- A path-specific instruction's `applyTo` pattern should match the intended files.
- Instructions guide generation; they do not guarantee correctness or override
  security policy.
