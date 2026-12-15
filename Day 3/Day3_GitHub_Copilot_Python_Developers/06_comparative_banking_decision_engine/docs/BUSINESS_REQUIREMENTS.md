# Business Requirements — Fictional Banking Decision Engine

## Scope
Evaluate incoming transactions and decide whether they can be automatically
processed, require manager approval, require enhanced review, or must be rejected.

## Rule 1 — Validation
- Transaction ID is mandatory.
- Source and destination accounts are mandatory and must differ.
- Amount must be positive and finite.
- Currency must be INR, USD or EUR.
- Transaction type must be DOMESTIC or INTERNATIONAL.

## Rule 2 — Risk classification
- Amount <= INR 10,000: LOW
- INR 10,000 < amount <= INR 100,000: MEDIUM
- INR 100,000 < amount <= INR 500,000: HIGH
- Amount > INR 500,000: CRITICAL

## Rule 3 — Approval
- LOW: APPROVED
- MEDIUM: APPROVED
- HIGH: PENDING_APPROVAL
- CRITICAL: ENHANCED_REVIEW

## Rule 4 — International transactions
- International transactions above INR 100,000 require manager approval.
- International transactions above INR 500,000 require enhanced review.
- These rules are consistent with the risk decision rules above; critical risk
  remains enhanced review.

## Rule 5 — Audit
Every evaluated transaction must create an audit record containing transaction
ID, risk, decision, reason and timestamp.

## Rule 6 — Processing
Only APPROVED transactions can be marked PROCESSED. All other outcomes must be
marked NOT_PROCESSED.

## Acceptance criteria
- Invalid transactions are rejected and audited.
- Risk thresholds are implemented exactly, including inclusive boundaries.
- Approval decision is consistent with the risk and transaction type.
- Pending or enhanced-review transactions are never marked processed.
- Every evaluation creates an audit record.
- Unit tests cover positive, negative and boundary cases.

## Assumptions and limitations
All amounts in the lab are treated as INR-equivalent for threshold exercises,
even when a currency field is USD or EUR. A real system must define currency
conversion, FX source, effective time, precision, limits by currency, and
jurisdiction-specific policy. The audit repository is in-memory only.
These rules are fictional training rules and are not production banking policy.
