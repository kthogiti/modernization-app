# TODO
Generate a transaction validator.

Rules:
- Amount must be numeric, finite and greater than zero.
- Maximum amount: INR 1,000,000.
- Amount strictly above INR 500,000 requires manager approval.
- Supported currencies: INR, USD, EUR.
- Return status, message and approval_required.

Tasks:
- [ ] Invoke the zero-shot prompt.
- [ ] Generate implementation and tests.
- [ ] Test exact threshold and maximum boundaries.
- [ ] Refine based on test results.
