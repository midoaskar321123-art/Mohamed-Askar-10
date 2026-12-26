# Empirical analysis of Insertion Sort
import random
import time
import matplotlib.pyplot as plt


def insertion_sort(a):
    """Sort a copy of a. Return (sorted list, comparisons, shifts)."""
    a = a[:]
    comparisons = shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] <= key:
                break
            a[j + 1] = a[j]          # shift right
            shifts += 1
            j -= 1
        a[j + 1] = key
    return a, comparisons, shifts


def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def measure(function, data, repeat=3):
    """Best time of several runs, in milliseconds."""
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        function(data)
        best = min(best, time.perf_counter() - start)
    return best * 1000


random.seed(1)
sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
names = ["Sorted", "Reverse sorted", "Random"]
times = {name: [] for name in names}
merge_times = []

print(f"{'n':>5} {'input':<15} {'comparisons':>12} {'shifts':>12} {'time (ms)':>10}")
for n in sizes:
    inputs = {
        "Sorted": list(range(n)),
        "Reverse sorted": list(range(n, 0, -1)),
        "Random": random.sample(range(n), n),
    }
    for name in names:
        result, comparisons, shifts = insertion_sort(inputs[name])
        assert result == sorted(inputs[name])
        t = measure(insertion_sort, inputs[name])
        times[name].append(t)
        print(f"{n:>5} {name:<15} {comparisons:>12} {shifts:>12} {t:>10.2f}")
    merge_times.append(measure(merge_sort, inputs["Random"]))
    print(f"{n:>5} {'Merge (random)':<15} {'':>12} {'':>12} {merge_times[-1]:>10.2f}")

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
for name in names:
    plt.plot(sizes, times[name], marker="o", label=name)
plt.title("Insertion sort")
plt.xlabel("n")
plt.ylabel("Time (ms)")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(sizes, times["Random"], marker="o", label="Insertion sort")
plt.plot(sizes, merge_times, marker="s", label="Merge sort")
plt.title("Random input")
plt.xlabel("n")
plt.ylabel("Time (ms)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("chart.png", dpi=180)
plt.show()
