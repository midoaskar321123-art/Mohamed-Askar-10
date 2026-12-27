"""Time naive recursion against DP. Needs: pip install matplotlib"""
import timeit

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from change import dp_change, naive_count

COINS = (1, 3, 4)
amounts = [5, 10, 15, 20, 25, 30]
naive, dp = [], []
print("amount | naive (ms) | DP (ms)")
for a in amounts:
    naive.append(min(timeit.repeat(lambda: naive_count(a, COINS), number=1, repeat=3)) * 1000)
    dp.append(min(timeit.repeat(lambda: dp_change(a, COINS), number=1, repeat=3)) * 1000)
    print(f"{a:6} | {naive[-1]:10.3f} | {dp[-1]:.4f}")

plt.plot(amounts, naive, marker="o", label="Naive recursion")
plt.plot(amounts, dp, marker="o", label="DP")
plt.yscale("log")
plt.xlabel("Amount (coins 1, 3, 4)")
plt.ylabel("Time (ms, log scale)")
plt.title("Coin Change: naive vs DP")
plt.legend()
plt.savefig("benchmark.png", dpi=150)
