---
name: few-shot-risk-classifier
description: Generate a risk classifier from examples and explicit ranges.
---

Implement `classify_transaction(amount)` using these examples:
5000 -> LOW; 75000 -> MEDIUM; 250000 -> HIGH; 750000 -> CRITICAL.

Use exact ranges:
0 < amount <= 10000 LOW;
10000 < amount <= 100000 MEDIUM;
100000 < amount <= 500000 HIGH;
above 500000 CRITICAL.

Reject zero, negative, Boolean and non-numeric values with ValueError.
Add type hints, docstring and pytest tests for examples and every boundary.
List files to be changed before implementation.
