# Lab 4 – Copilot Prompts

**Important:** The implementation is intentionally not included in this package. Run these prompts in VS Code so Copilot generates the requested code or documentation during the exercise.

## Prompt 1 – Analyze algorithm and behavior
**Copilot mode:** Ask

```text
Analyze find_approved_transactions in transaction_lookup.py. Explain time complexity in terms of transaction count n and approved-ID count m. Explain why nested lookup is expensive, whether a set is appropriate, memory trade-offs and ordering/duplicate-ID behavior that must be preserved. Do not modify code.
```

## Prompt 2 – Generate optimized implementation
**Copilot mode:** Edit

```text
Optimize find_approved_transactions using an appropriate Python data structure. Preserve the current behavior of returning matching transaction dictionaries in input transaction order. Do not mutate input records. Consider duplicate approved IDs and explain behavior assumptions. Add type hints and a docstring. Modify only transaction_lookup.py.
```

## Prompt 3 – Generate benchmark and tests
**Copilot mode:** Edit

```text
Generate benchmark.py and test_transaction_lookup.py. Benchmark the original nested-loop algorithm against the optimized implementation using timeit with multiple repetitions. Build data outside timed statements where practical. Verify both implementations return identical outputs before comparing timings. Report seconds and percentage improvement without hardcoding expected performance. Add tests for ordering, duplicate approved IDs, empty inputs and no matches.
```
