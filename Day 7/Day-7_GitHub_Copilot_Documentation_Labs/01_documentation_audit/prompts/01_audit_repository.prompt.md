Act as a senior Python documentation auditor. Inspect this workspace, including source, tests, dependency files and existing Markdown. Do not edit application code.

Identify documentation gaps in:
- setup and prerequisites
- configuration and secrets handling
- public modules, classes and functions
- business rules and validation
- API/interface usage
- tests and expected behavior
- architecture and dependencies
- troubleshooting and contribution guidance

For each finding cite the exact file and symbol or heading that supports it. Classify severity as Critical, High, Medium or Low; explain user/developer impact and recommend a concrete artifact or correction. Distinguish confirmed gaps from assumptions. Do not invent features, endpoints, configuration keys or runtime behavior.

Create DOCUMENTATION_AUDIT.md with an executive summary, evidence-based findings table and scope/limitations.
