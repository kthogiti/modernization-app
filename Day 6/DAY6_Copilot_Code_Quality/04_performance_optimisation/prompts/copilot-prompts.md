# Lab 4 – GitHub Copilot Prompts

Run prompts in sequence. Use Ask for analysis, Edit for focused implementation and Agent for coordinated multi-file work. Review generated changes before accepting them.

## Prompt 1 – Analyze complexity and bottleneck
**Suggested mode:** Ask

```text
Analyze find_approved_transactions in transaction_lookup.py. Explain its time complexity in terms of transaction count n and approved-ID count m. Explain why nested lookup is expensive, whether a set is appropriate, memory trade-offs and any ordering or duplicate-ID behavior that must be preserved. Do not modify code.
```

## Prompt 2 – Optimize lookup
**Suggested mode:** Edit

```text
Optimize find_approved_transactions using an appropriate Python data structure. Preserve the current behavior of returning matching transaction dictionaries in input transaction order. Do not mutate the input records. Consider duplicate approved IDs and explain any behavior assumptions. Add type hints and a docstring.
```

## Prompt 3 – Complete a fair benchmark
**Suggested mode:** Edit

```text
Complete benchmark.py. Include a local reference implementation of the original nested-loop algorithm and benchmark it against the optimized function using timeit with multiple repetitions. Verify both outputs are equal before reporting timings. Display seconds and percentage improvement. Keep dataset construction outside the timed statement where practical, and explain that results depend on hardware and workload.
```

## Verification instruction
Do not treat generated code as verified. Run the commands in the lab README, inspect the diff and record actual results.