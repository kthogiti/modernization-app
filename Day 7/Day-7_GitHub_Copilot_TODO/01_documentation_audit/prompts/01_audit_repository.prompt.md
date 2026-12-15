Act as a senior Python documentation auditor. Inspect the entire workspace, source, tests, dependencies and existing Markdown. Do not modify application code.

Find gaps in setup, configuration, secrets handling, public modules/classes/functions, business rules, API/interface usage, tests, architecture/dependencies, troubleshooting and contribution guidance.

For each finding cite exact file/symbol/heading, severity (Critical/High/Medium/Low), impact and recommended artifact/action. Distinguish evidence from assumptions. Do not invent functionality, endpoints, configuration or runtime behavior.

Generate a new `DOCUMENTATION_AUDIT.md` with executive summary, scope, evidence-based findings table, risks and limitations.
