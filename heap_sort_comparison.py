# Heap sort vs quicksort vs merge sort: running time and comparisons
import math
import random
import time
import matplotlib.pyplot as plt

comparisons = 0


def le(a, b):
    """a <= b, counted as one comparison."""
    global comparisons
    comparisons += 1
    return a <= b


def max_heapify(a, i, size):
    while True:
        left, right, largest = 2 * i + 1, 2 * i + 2, i
        if left < size and not le(a[left], a[largest]):
            largest = left
        if right < size and not le(a[right], a[largest]):
            largest = right
        if largest == i:
            return
        a[i], a[largest] = a[largest], a[i]
        i = largest


def build_max_heap(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        max_heapify(a, i, len(a))


def heap_sort(a):
    a = a[:]
    build_max_heap(a)
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        max_heapify(a, 0, end)
    return a


def merge_sort(a):
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if le(left[i], right[j]):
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
        k = random.randint(p, r)          # random pivot
        a[k], a[r] = a[r], a[k]
        x, i = a[r], p - 1
        for j in range(p, r):
            if le(a[j], x):
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[r] = a[r], a[i + 1]
        sort(p, i)
        sort(i + 2, r)

    sort(0, len(a) - 1)
    return a


ALGORITHMS = {"Heap": heap_sort, "Quick": quick_sort, "Merge": merge_sort}
SIZES = [1000, 10000, 100000, 1000000]


def test():
    cases = [[], [1], [3, 3, 1, 3], list(range(100)), list(range(100, 0, -1)),
             random.sample(range(1000), 1000)]
    for case in cases:
        for name, sort in ALGORITHMS.items():
            assert sort(case) == sorted(case), name
    print("All tests passed.")


def run():
    global comparisons
    times, counts = {}, {}
    for n in SIZES:
        data = random.sample(range(n), n)
        for name, sort in ALGORITHMS.items():
            comparisons = 0
            start = time.perf_counter()
            sort(data)
            times[name, n] = time.perf_counter() - start
            counts[name, n] = comparisons
            print(f"n={n:<8} {name:<6} {times[name, n] * 1000:10.1f} ms  {comparisons:>10} comparisons")
    return times, counts


def plot(times, counts):
    plt.figure(figsize=(11, 4))
    plt.subplot(1, 2, 1)
    for name in ALGORITHMS:
        plt.loglog(SIZES, [times[name, n] * 1000 for n in SIZES], marker="o", label=name)
    plt.title("Running time")
    plt.xlabel("n")
    plt.ylabel("Time (ms)")
    plt.grid(True)
    plt.legend()

    plt.subplot(1, 2, 2)
    for name in ALGORITHMS:
        ratio = [counts[name, n] / (n * math.log2(n)) for n in SIZES]
        plt.semilogx(SIZES, ratio, marker="o", label=name)
    plt.title("Comparisons / (n log2 n)")
    plt.xlabel("n")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("heap_chart.png", dpi=180)
    plt.show()


if __name__ == "__main__":
    random.seed(1)
    test()
    plot(*run())
