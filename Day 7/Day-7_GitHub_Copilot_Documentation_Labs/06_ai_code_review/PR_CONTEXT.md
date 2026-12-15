# Pull Request Context – Payment Fast Path

Business requirement:
- Accept positive payment amounts only.
- Support domestic and international payments.
- The service must not report a payment as accepted if validation fails.
- Processing fee rates are domestic 1.0%, international 2.5%.
- Minimum fee is 1.00.
- Amounts and fees must use decimal arithmetic and round to two decimal places.
- A payment reference is required.
- The API should return clear validation errors.

Review the feature branch as proposed. The code is intentionally flawed for a training review. Do not use it for real payments.
