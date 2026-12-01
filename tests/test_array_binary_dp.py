import unittest

from solutions import array as arr
from solutions import binary as bits
from solutions import dynamic_programming as dp


class Array(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(arr.two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(arr.two_sum([3, 3], 6), [0, 1])

    def test_max_profit(self):
        self.assertEqual(arr.max_profit([7, 1, 5, 3, 6, 4]), 5)
        self.assertEqual(arr.max_profit([7, 6, 4, 3, 1]), 0)

    def test_contains_duplicate(self):
        self.assertTrue(arr.contains_duplicate([1, 2, 3, 1]))
        self.assertFalse(arr.contains_duplicate([1, 2, 3, 4]))

    def test_product_except_self(self):
        self.assertEqual(arr.product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])
        self.assertEqual(arr.product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])

    def test_max_subarray(self):
        self.assertEqual(arr.max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
        self.assertEqual(arr.max_subarray([-3, -1, -2]), -1)

    def test_max_product(self):
        self.assertEqual(arr.max_product([2, 3, -2, 4]), 6)
        self.assertEqual(arr.max_product([-2, 0, -1]), 0)
        self.assertEqual(arr.max_product([-2, 3, -4]), 24)

    def test_find_min_rotated(self):
        self.assertEqual(arr.find_min_rotated([3, 4, 5, 1, 2]), 1)
        self.assertEqual(arr.find_min_rotated([11, 13, 15, 17]), 11)

    def test_search_rotated(self):
        self.assertEqual(arr.search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(arr.search_rotated([4, 5, 6, 7, 0, 1, 2], 3), -1)
        self.assertEqual(arr.search_rotated([1], 1), 0)

    def test_three_sum(self):
        self.assertEqual(sorted(arr.three_sum([-1, 0, 1, 2, -1, -4])), [[-1, -1, 2], [-1, 0, 1]])
        self.assertEqual(arr.three_sum([0, 0, 0, 0]), [[0, 0, 0]])

    def test_max_area(self):
        self.assertEqual(arr.max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)


class Binary(unittest.TestCase):
    def test_get_sum(self):
        for a, b in ((1, 2), (2, 3), (-1, 1), (-5, -7), (1000, -1)):
            self.assertEqual(bits.get_sum(a, b), a + b)

    def test_hamming_weight(self):
        self.assertEqual(bits.hamming_weight(11), 3)
        self.assertEqual(bits.hamming_weight(2147483645), 30)

    def test_count_bits(self):
        self.assertEqual(bits.count_bits(5), [0, 1, 1, 2, 1, 2])

    def test_missing_number(self):
        self.assertEqual(bits.missing_number([3, 0, 1]), 2)
        self.assertEqual(bits.missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]), 8)

    def test_reverse_bits(self):
        self.assertEqual(bits.reverse_bits(43261596), 964176192)
        self.assertEqual(bits.reverse_bits(1), 2147483648)


class DynamicProgramming(unittest.TestCase):
    def test_climb_stairs(self):
        self.assertEqual([dp.climb_stairs(n) for n in (1, 2, 3, 5)], [1, 2, 3, 8])

    def test_coin_change(self):
        self.assertEqual(dp.coin_change([1, 2, 5], 11), 3)
        self.assertEqual(dp.coin_change([2], 3), -1)
        self.assertEqual(dp.coin_change([1], 0), 0)

    def test_lis(self):
        self.assertEqual(dp.length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(dp.length_of_lis([7, 7, 7]), 1)

    def test_lcs(self):
        self.assertEqual(dp.longest_common_subsequence("abcde", "ace"), 3)
        self.assertEqual(dp.longest_common_subsequence("abc", "def"), 0)

    def test_word_break(self):
        self.assertTrue(dp.word_break("leetcode", ["leet", "code"]))
        self.assertTrue(dp.word_break("applepenapple", ["apple", "pen"]))
        self.assertFalse(dp.word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))

    def test_combination_sum4(self):
        self.assertEqual(dp.combination_sum4([1, 2, 3], 4), 7)
        self.assertEqual(dp.combination_sum4([9], 3), 0)

    def test_combination_sum(self):
        self.assertEqual(dp.combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])
        self.assertEqual(dp.combination_sum([2], 1), [])

    def test_rob(self):
        self.assertEqual(dp.rob([2, 7, 9, 3, 1]), 12)
        self.assertEqual(dp.rob_circular([2, 3, 2]), 3)
        self.assertEqual(dp.rob_circular([1, 2, 3, 1]), 4)
        self.assertEqual(dp.rob_circular([5]), 5)

    def test_num_decodings(self):
        for s, want in (("12", 2), ("226", 3), ("06", 0), ("10", 1), ("2101", 1), ("11106", 2)):
            self.assertEqual(dp.num_decodings(s), want, s)

    def test_unique_paths(self):
        self.assertEqual(dp.unique_paths(3, 7), 28)
        self.assertEqual(dp.unique_paths(3, 2), 3)

    def test_can_jump(self):
        self.assertTrue(dp.can_jump([2, 3, 1, 1, 4]))
        self.assertFalse(dp.can_jump([3, 2, 1, 0, 4]))


if __name__ == "__main__":
    unittest.main()
