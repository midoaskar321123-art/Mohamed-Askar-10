# Sorting Benchmark Lab

Compares insertion sort, merge sort, quicksort (random pivot) and Python's `sorted()`
on sorted, reversed and random data, for n = 1,000 to 100,000.

## Run
    pip install matplotlib
    python sorting_benchmark.py

The program tests all four functions, times them, and saves `benchmark.png`.

Insertion sort is skipped above n = 20,000 on reversed and random input, because it takes minutes.
