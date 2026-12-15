# TODO
Build order processing with product availability, order value, discounts, shipping,
order status and audit history.

Examples:
- STANDARD, subtotal 1,000, available: no discount, shipping 100.
- PREMIUM, subtotal 6,000, available: 10% discount, free shipping.
- Any tier with unavailable item: REJECTED.

Tasks:
- [ ] Generate initial implementation with few-shot prompting.
- [ ] Make thresholds explicit.
- [ ] Generate tests.
- [ ] Add VIP tier with 15% discount as a multi-file change.
- [ ] Verify STANDARD/PREMIUM regression tests.
