# Assignment — E-commerce Order Processing

## Prompt 1 — Structured requirement
Build an order processing application that validates product availability,
calculates order value, applies customer discounts, calculates shipping, decides
whether the order can proceed, and records an audit trail. Use Decimal for money,
type hints and pytest.

## Prompt 2 — Example-driven
Examples:
- STANDARD, subtotal 1000, available → no discount, shipping 100
- PREMIUM, subtotal 6000, available → 10% discount, free shipping
- Any tier, unavailable item → REJECTED
Use these examples and explicitly define the thresholds.

## Prompt 3 — Multi-file feature change
Introduce a VIP customer tier with a 15% discount. Identify all impacted files,
update model validation, pricing logic, tests and documentation. Preserve
STANDARD and PREMIUM behaviour. List the plan before modifying files.

## Prompt 4 — Review
Review arithmetic precision, rounding, invalid values, discount boundaries,
shipping boundaries, missing audit events and regression tests.
