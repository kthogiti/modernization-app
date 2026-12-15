# Project 5 – Threading and Multiprocessing

## Objective
Compare sequential, thread-pool and process-pool execution for the same CPU-heavy function.

## Steps in VS Code
1. Open `main.py`.
2. Run `python 05_threading_multiprocessing/main.py` from the package root.
3. Observe the duration of sequential, threaded and process-pool runs.
4. Change `NUMBERS` or `MAX_WORKERS` and run again.
5. Record the measurements. Do not assume a particular approach will always win.

## Concepts
- ThreadPoolExecutor is often useful for blocking I/O.
- ProcessPoolExecutor can use multiple CPU cores for CPU-bound work.
- Process creation, serialization and scheduling have overhead.
- Standard GIL-enabled CPython limits simultaneous execution of Python bytecode across threads in one process.
