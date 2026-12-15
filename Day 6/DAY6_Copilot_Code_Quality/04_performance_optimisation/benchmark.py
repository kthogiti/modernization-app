import timeit

from transaction_lookup import find_approved_transactions


def run_benchmark():
    transactions = [
        {"id": f"TXN{i}", "amount": i * 100}
        for i in range(10000)
    ]
    approved_ids = [f"TXN{i}" for i in range(0, 10000, 2)]

    # TODO 1: Preserve a reference implementation of the original algorithm.
    # TODO 2: Benchmark original and optimized functions with timeit.
    # TODO 3: Use multiple repetitions and report average or best time.
    # TODO 4: Verify outputs are identical before comparing timings.
    # TODO 5: Report percentage improvement only when the baseline is non-zero.


if __name__ == "__main__":
    run_benchmark()
