# Lab 02 – Python Docstrings and Rendered Reference

## Objective
Document a Python module using Google-style docstrings and generate rendered HTML reference documentation.

## Step-by-step

1. Open this folder in VS Code.
2. Create/activate `.venv`; install `requirements.txt`.
3. Run `pytest -q`.
4. Inspect `src/fee_service.py` and `tests/`.
5. In Copilot Chat, open `prompts/document_module.prompt.md`.
6. Ask Copilot to document module, class and public functions. Explicitly preserve implementation.
7. Review parameter types, return types, exceptions, rounding and boundary behavior against tests.
8. Save changes and run tests again.
9. Generate HTML: `pdoc src/fee_service.py -o site/api`.
10. Open `site/api/fee_service.html` in a browser.
11. Compare rendered docs with the implementation.

## Useful Python checks

```python
from src.fee_service import calculate_fee
print(calculate_fee.__doc__)
help(calculate_fee)
```

## Expected outputs
- Documented `src/fee_service.py`
- `site/api/fee_service.html`

## Acceptance checklist
- [ ] Module docstring exists.
- [ ] Public functions document args, returns and raises.
- [ ] Descriptions match actual behavior.
- [ ] No implementation changes.
- [ ] Tests pass before and after.
- [ ] HTML reference generated and inspected.

Note: pdoc documents Python docstrings; it does not create docstrings automatically.
