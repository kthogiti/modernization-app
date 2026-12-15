# Demo 02 – Inline Suggestions and Keyboard-Driven Acceptance

## Goal
Complete a partially written utility class using inline suggestions, without manually typing the implementation logic.

## Step-by-step
1. Open this folder in VS Code.
2. Open `employee_utility.py`.
3. The method bodies contain TODO comments and `pass`.
4. Place the cursor on the blank line after each TODO comment.
5. Start typing only the method signature if needed; pause for the ghost-text suggestion.
6. Review the full suggestion. Press `Tab` to accept, `Esc` to dismiss.
7. Use the next/previous suggestion shortcuts shown in VS Code Keyboard Shortcuts if available.
8. Repeat for all methods.
9. Run `python verify.py` after completing the methods.

## Keyboard notes
Default VS Code inline completion commonly uses `Tab` to accept and `Esc` to dismiss. Keybindings can vary by version and user configuration. Use **File → Preferences → Keyboard Shortcuts** and search for “Accept Inline Suggestion” to confirm.

## Copilot prompt / inline comment
```text
Complete this method according to the TODO comment. Use type hints,
validate invalid input, return the documented type, and do not modify
other methods.
```

## Acceptance criteria
- No implementation logic is manually typed during the keyboard-only exercise.
- Suggestions are reviewed before acceptance.
- `verify.py` runs successfully.
