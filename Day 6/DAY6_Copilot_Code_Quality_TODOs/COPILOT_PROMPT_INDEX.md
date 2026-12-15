# Day 6 – Copilot Prompt Index

| Lab | Prompt sequence |
|---|---|
| 01 Debugging | Ask → Edit → Edit |
| 02 Legacy comprehension | Ask → Ask/Agent → Ask |
| 03 Refactoring | Ask → Edit → Agent |
| 04 Performance | Ask → Edit → Edit |
| 05 DRY | Ask → Agent → Agent |
| 06 Maintainability | Ask → Edit → Agent |
| 07 Modernization | Ask → Ask → Agent → Agent → Agent → Agent |

All prompts are in each lab's `prompts/copilot-prompts.md`.

## Prompting discipline
Each prompt specifies:
- Target files.
- Whether source modification is allowed.
- Required behavior and constraints.
- Expected generated artifacts.
- Verification expectations.

Run prompts in order. Review the output and diff before accepting changes.
