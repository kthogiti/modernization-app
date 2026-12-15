# Day 6 – Copilot Prompt Index

Each lab contains its own `prompts/copilot-prompts.md` file. Use these in sequence.

| Lab | Primary Copilot workflow |
|---|---|
| 01 Debugging | Ask → Edit → Edit |
| 02 Legacy comprehension | Ask → Ask/Agent → Ask |
| 03 Refactoring | Ask → Edit → Agent |
| 04 Performance | Ask → Edit → Edit |
| 05 DRY | Ask → Agent → Agent |
| 06 Maintainability | Ask → Edit → Agent |
| 07 Modernization | Ask → Ask → Agent → Agent → Agent → Agent |

## Prompting tips
- Name the target files explicitly.
- State whether Copilot may modify files.
- Specify behavior that must remain unchanged.
- Ask for tests and actual execution evidence.
- Ask Copilot to identify assumptions and ambiguities.
- Use a narrow prompt for a focused change; use Agent for coordinated multi-file work.
- Review diffs before accepting changes.
