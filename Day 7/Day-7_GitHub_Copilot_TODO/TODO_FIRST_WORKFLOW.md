# Required TODO-First Workflow

1. Read the TODO in the named file.
2. Inspect related source, tests and configuration.
3. Open the matching prompt in `prompts/` and execute it in Copilot Chat.
4. Ask Copilot to generate the requested artifact at the exact path.
5. Review the diff and remove unsupported claims.
6. Run the stated tests or renderer.
7. Record actual results and commit only reviewed changes.

No generated output is considered complete until a learner executes the prompt and validates it.
