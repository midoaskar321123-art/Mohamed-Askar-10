import unittest

from change import EGP, dp_change, greedy_change, naive_count, to_piastres


class ChangeTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(dp_change(0), [])

    def test_egyptian_change(self):
        self.assertEqual(dp_change(36575), [20000, 10000, 5000, 1000, 500, 50, 25])

    def test_dp_beats_greedy(self):
        self.assertEqual(dp_change(6, (1, 3, 4)), [3, 3])
        self.assertEqual(len(greedy_change(6, (1, 3, 4))), 3)

    def test_impossible(self):
        self.assertIsNone(dp_change(10))
        self.assertIsNone(dp_change(3, (2,)))

    def test_matches_naive(self):
        for coins in ((1, 3, 4), (2, 5), (1, 5, 7)):
            for a in range(18):
                pieces = dp_change(a, coins)
                if pieces is None:
                    self.assertEqual(naive_count(a, coins), float("inf"))
                else:
                    self.assertEqual(sum(pieces), a)
                    self.assertEqual(len(pieces), naive_count(a, coins))

    def test_input(self):
        self.assertEqual(to_piastres("12.25"), 1225)
        for bad in ("-1", "abc", "1.001", "nan", "inf"):
            with self.assertRaises(ValueError):
                to_piastres(bad)


if __name__ == "__main__":
    unittest.main()
