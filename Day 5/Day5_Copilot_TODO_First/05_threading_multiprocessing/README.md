# Project 5 – Threading and Multiprocessing

## Objective
Compare sequential, thread-pool and process-pool execution using the same deterministic CPU-bound workload.

## Step-by-step in VS Code
1. Inspect the TODOs in `main.py`.
2. Execute Prompt 1 to implement the CPU workload and timing helper.
3. Execute Prompt 2 to implement the three execution strategies.
4. Run: `python 05_threading_multiprocessing/main.py`.
5. Record the timings on your machine.
6. Change workload size and worker count, then rerun.
7. Verify all approaches return identical results.
8. Ask Copilot to explain why a thread pool may not speed up CPU-bound Python code in standard GIL-enabled CPython.

## Acceptance criteria
- Same inputs and function used for all strategies.
- Measures sequential, thread-pool and process-pool execution.
- Uses a `if __name__ == "__main__"` guard.
- Confirms result equality.
- Reports measured durations without claiming a guaranteed speedup.
