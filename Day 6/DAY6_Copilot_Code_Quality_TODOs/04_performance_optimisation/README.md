# Lab 4 – Performance Optimisation
**Duration:** 35 minutes

## Scenario
Transaction lookup uses nested loops to match transaction IDs against approved IDs.

## TODOs
1. Run `python main.py`.
2. Complete `benchmark.py` only by executing the supplied Copilot prompts.
3. Run Prompt 1 in Ask mode to understand complexity and behavior.
4. Run Prompt 2 in Edit mode to generate the optimized function.
5. Run Prompt 3 in Edit mode to generate benchmark code.
6. Run `python benchmark.py`.
7. Run `python -m cProfile -s cumulative main.py`.
8. Verify output equivalence and record measured times.

Do not assume a speedup. Record actual timings from your machine.
