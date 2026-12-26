# Sorting Benchmark Lab: insertion sort, merge sort, quicksort and sorted()
import random
import time
import matplotlib.pyplot as plt


def insertion_sort(a):
    a = a[:]
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(a):
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]


def quick_sort(a):
    a = a[:]

    def sort(p, r):
        if p >= r:
            return
        k = random.randint(p, r)          # random pivot avoids the O(n^2) case
        a[k], a[r] = a[r], a[k]
        x, i = a[r], p - 1
        for j in range(p, r):
            if a[j] <= x:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[r] = a[r], a[i + 1]
        sort(p, i)
        sort(i + 2, r)

    sort(0, len(a) - 1)
    return a


ALGORITHMS = {"Insertion": insertion_sort, "Merge": merge_sort,
              "Quick": quick_sort, "sorted()": sorted}
SIZES = [1000, 5000, 10000, 20000, 50000, 100000]
INPUTS = ["Sorted", "Reversed", "Random"]
INSERTION_LIMIT = 20000      # larger reversed/random inputs take minutes


def make_input(kind, n):
    if kind == "Sorted":
        return list(range(n))
    if kind == "Reversed":
        return list(range(n, 0, -1))
    return random.sample(range(n), n)


def test():
    for case in ([], [5], [2, 2, 1, 2], list(range(50)), list(range(50, 0, -1)),
                 random.sample(range(500), 500)):
        for name, f in ALGORITHMS.items():
            assert f(case) == sorted(case), name
    print("All tests passed.")


def run():
    results = {}                          # (kind, algorithm, n) -> seconds
    for n in SIZES:
        for kind in INPUTS:
            data = make_input(kind, n)
            for name, f in ALGORITHMS.items():
                if name == "Insertion" and n > INSERTION_LIMIT and kind != "Sorted":
                    continue
                best = float("inf")
                for _ in range(3 if n <= 10000 else 1):
                    start = time.perf_counter()
                    f(data)
                    best = min(best, time.perf_counter() - start)
                results[kind, name, n] = best
                print(f"n={n:<7} {kind:<9} {name:<10} {best * 1000:10.2f} ms")
    return results


def plot(results):
    plt.figure(figsize=(12, 4))
    for k, kind in enumerate(INPUTS, 1):
        plt.subplot(1, 3, k)
        for name in ALGORITHMS:
            ns = [n for n in SIZES if (kind, name, n) in results]
            plt.loglog(ns, [results[kind, name, n] * 1000 for n in ns],
                       marker="o", label=name)
        plt.title(kind + " input")
        plt.xlabel("n")
        plt.ylabel("Time (ms)")
        plt.grid(True)
        plt.legend()
    plt.tight_layout()
    plt.savefig("benchmark.png", dpi=180)
    plt.show()


if __name__ == "__main__":
    random.seed(1)
    test()
    plot(run())
