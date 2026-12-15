# Lab 02 – Python Docstrings and Rendered Reference

1. Open this folder; create/activate venv; install requirements.
2. Run `pytest -q` before changes.
3. Inspect `src/fee_service.py` and its tests.
4. Open `prompts/document_module.prompt.md` and execute it in Copilot Chat.
5. Ask Copilot to replace TODO docstrings with Google-style module/class/function docstrings.
6. Review Args, Returns, Raises, business rules, minimum fee and rounding against code/tests.
7. Confirm no executable statements or signatures changed.
8. Run `pytest -q` again.
9. Generate HTML: `pdoc src/fee_service.py -o site/api`.
10. Open `site/api/fee_service.html` and inspect the rendered reference.

Output: Copilot-generated docstrings and pdoc HTML. No completed docstrings are supplied.
