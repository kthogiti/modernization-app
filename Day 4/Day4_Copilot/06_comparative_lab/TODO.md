# TODO — Fictional classroom rules
Validation: ID, source and destination required; accounts differ; amount positive
and finite; currency INR/USD/EUR; type DOMESTIC/INTERNATIONAL.
Risk: <=10,000 LOW; <=100,000 MEDIUM; <=500,000 HIGH; above 500,000 CRITICAL.
Decision: LOW/MEDIUM APPROVED; HIGH PENDING_APPROVAL; CRITICAL ENHANCED_REVIEW.
International above 100,000 requires at least approval; above 500,000 enhanced review.
Audit every decision with ID, risk, decision, reason and timestamp.
Only APPROVED can be marked PROCESSED.

Tasks:
- [ ] Zero-shot experiment.
- [ ] Few-shot experiment on a clean copy/branch.
- [ ] Structured decomposition on a clean copy/branch.
- [ ] Context-aware multi-file implementation.
- [ ] Iterative refinement using test output.
- [ ] Compare tests, defects and time.

Note: Training rules only. Currency thresholds are treated as INR-equivalent.
