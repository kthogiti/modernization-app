# TODO
Implement `classify_transaction(amount)`.

Examples:
- 5,000 → LOW
- 75,000 → MEDIUM
- 250,000 → HIGH
- 750,000 → CRITICAL

Exact boundaries:
- 0 < amount <= 10,000: LOW
- 10,000 < amount <= 100,000: MEDIUM
- 100,000 < amount <= 500,000: HIGH
- amount > 500,000: CRITICAL

Tasks:
- [ ] Invoke few-shot prompt.
- [ ] Ask Copilot to explain inferred pattern.
- [ ] Generate boundary and invalid-input tests.
- [ ] Run and refine.
