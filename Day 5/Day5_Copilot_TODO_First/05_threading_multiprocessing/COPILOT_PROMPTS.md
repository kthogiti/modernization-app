# Copilot prompts – Project 5

## Prompt 1 – Workload and timing
> Implement TODOs 1 and 2 in `main.py`. Create a deterministic CPU-bound calculation that returns the sum of squares from zero up to, but not including, the input number. Implement a reusable timing helper using time.perf_counter. Return results and elapsed seconds.

## Prompt 2 – Execution strategies
> Implement TODOs 3, 4, 5 and 6. Run identical inputs sequentially, with ThreadPoolExecutor and with ProcessPoolExecutor. Use MAX_WORKERS. Ensure the process pool is created under the main guard for Windows compatibility. Verify that all outputs match. Print timings and explain why results vary by machine and workload size.

## Prompt 3 – Interpretation
> Interpret the measured results. Explain the difference between concurrency and parallelism, why threads are often useful for blocking I/O, and why process pools may help CPU-bound work in standard GIL-enabled CPython. Do not claim a universal winner.
