# Demo 06 — Comparative Lab

Run each experiment in a clean Git branch or separate copy to avoid contamination.

A. Zero-shot: ask Copilot to build the app from TODO.md; record assumptions and defects.
B. Few-shot: provide representative input/output examples; check unshown boundaries.
C. Structured: invoke `/comparative-banking-lab`, request plan only, then implement modules.
D. Context-aware: attach model, validator, risk, approval, audit and service files;
   ask for impacted-file list before a coordinated change.
E. Refinement: run tests, paste actual failures, ask for minimal fixes, retest.

Use the same acceptance criteria across strategies. Record pass/fail counts, defects,
elapsed time and 1–5 scores for accuracy, quality, architecture and prompt clarity.
