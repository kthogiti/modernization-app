# TODO
Build a modular transaction evaluation app.

Modules: transaction model, validator, risk engine, approval engine, orchestration.
Rules: positive finite amount; INR/USD/EUR; <=10,000 LOW; <=100,000 MEDIUM;
<=500,000 HIGH; above 500,000 CRITICAL. LOW/MEDIUM APPROVED; HIGH
PENDING_APPROVAL; CRITICAL ENHANCED_REVIEW.

Tasks:
- [ ] Ask Copilot for plan only.
- [ ] Review modules, dependencies and interfaces.
- [ ] Generate one module at a time.
- [ ] Generate tests and integrate.
