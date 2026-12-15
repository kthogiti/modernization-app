# Lab 4 – Performance Optimisation
**Suggested time:** 35 minutes

## Scenario
A transaction lookup uses nested loops to match transaction IDs against an approved-ID collection.

## Step-by-step
1. Run `python main.py` to see the baseline result.
2. Run `python benchmark.py` after completing its TODOs, or first ask Copilot to complete it.
3. Run Prompt 1 in Ask mode and discuss algorithmic complexity.
4. Run Prompt 2 in Edit mode to optimize lookup while preserving order.
5. Run Prompt 3 to complete benchmarking.
6. Run `python benchmark.py`.
7. Run `python -m cProfile -s cumulative main.py`.
8. Confirm both versions return identical results.

## Learner TODOs
- Explain the nested-loop complexity in terms of number of transactions and approved IDs.
- Record the baseline and optimized timings.
- Explain the memory/time trade-off of building a set.
- Avoid claiming a fixed speedup; results depend on hardware and data.
