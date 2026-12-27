"""Cashier Change Machine: fewest Egyptian notes and coins (Coin Change DP).

Money is handled in piastres (integers) to avoid floating point errors.
State:      dp[a] = fewest pieces that make amount a
Recurrence: dp[a] = 1 + min(dp[a - c]) over coins c <= a, dp[0] = 0
"""
from decimal import Decimal, InvalidOperation

EGP = (20000, 10000, 5000, 2000, 1000, 500, 100, 50, 25)


def dp_change(amount, coins=EGP):
    """Return the list of pieces (largest first), or None if impossible."""
    inf = float("inf")
    dp, pick = [0] + [inf] * amount, [0] * (amount + 1)
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a], pick[a] = dp[a - c] + 1, c
    if dp[amount] == inf:
        return None
    used = []
    while amount:
        used.append(pick[amount])
        amount -= pick[amount]
    return sorted(used, reverse=True)


def greedy_change(amount, coins=EGP):
    used = []
    for c in sorted(coins, reverse=True):
        n, amount = divmod(amount, c)
        used += [c] * n
    return used if amount == 0 else None


def naive_count(amount, coins):
    """Plain recursion, exponential time. Returns the fewest pieces (or inf)."""
    if amount == 0:
        return 0
    return min((1 + naive_count(amount - c, coins) for c in coins if c <= amount),
               default=float("inf"))


def to_piastres(text):
    try:
        value = Decimal(text) * 100
    except InvalidOperation:
        raise ValueError("not a number")
    if not value.is_finite() or value < 0 or value != int(value):
        raise ValueError("enter a positive amount with at most 2 decimals")
    if value > 10_000_000:
        raise ValueError("amount is too large (max 100000 EGP)")
    return int(value)


def main():
    try:
        price = to_piastres(input("Price (EGP): "))
        paid = to_piastres(input("Paid (EGP): "))
        if paid < price:
            raise ValueError("paid amount is less than the price")
    except ValueError as e:
        raise SystemExit(f"Error: {e}")
    rest = paid - price
    pieces = dp_change(rest)
    if pieces is None:
        raise SystemExit("Error: change cannot be made with these coins (use steps of 0.25)")
    print(f"Change: {rest / 100:.2f} EGP in {len(pieces)} pieces")
    for c in sorted(set(pieces), reverse=True):
        print(f"  {pieces.count(c)} x {c / 100:g} EGP")


if __name__ == "__main__":
    main()
