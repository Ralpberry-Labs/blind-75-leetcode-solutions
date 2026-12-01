import unittest

from solutions import heap as hp
from solutions import string as st
from solutions import tree as tr
from solutions.structures import build_tree, find, tree_values


class String(unittest.TestCase):
    def test_longest_substring(self):
        for s, want in (("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3), ("", 0), ("abba", 2)):
            self.assertEqual(st.length_of_longest_substring(s), want, s)

    def test_character_replacement(self):
        self.assertEqual(st.character_replacement("ABAB", 2), 4)
        self.assertEqual(st.character_replacement("AABABBA", 1), 4)

    def test_min_window(self):
        self.assertEqual(st.min_window("ADOBECODEBANC", "ABC"), "BANC")
        self.assertEqual(st.min_window("a", "a"), "a")
        self.assertEqual(st.min_window("a", "aa"), "")

    def test_anagrams(self):
        self.assertTrue(st.is_anagram("anagram", "nagaram"))
        self.assertFalse(st.is_anagram("rat", "car"))
        groups = sorted(sorted(g) for g in st.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
        self.assertEqual(groups, [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]])

    def test_parentheses(self):
        self.assertTrue(st.is_valid_parentheses("()[]{}"))
        self.assertFalse(st.is_valid_parentheses("(]"))
        self.assertFalse(st.is_valid_parentheses("(("))
        self.assertFalse(st.is_valid_parentheses(")"))

    def test_palindrome(self):
        self.assertTrue(st.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(st.is_palindrome("race a car"))
        self.assertTrue(st.is_palindrome(" "))

    def test_longest_palindrome(self):
        self.assertIn(st.longest_palindrome("babad"), ("bab", "aba"))
        self.assertEqual(st.longest_palindrome("cbbd"), "bb")

    def test_count_substrings(self):
        self.assertEqual(st.count_substrings("abc"), 3)
        self.assertEqual(st.count_substrings("aaa"), 6)

    def test_encode_decode(self):
        for strs in (["lint", "code", "love", "you"], ["", "#", "12#ab", ""], []):
            self.assertEqual(st.decode(st.encode(strs)), strs)


class Tree(unittest.TestCase):
    def test_depth_same_invert(self):
        self.assertEqual(tr.max_depth(build_tree([3, 9, 20, None, None, 15, 7])), 3)
        self.assertTrue(tr.is_same_tree(build_tree([1, 2, 3]), build_tree([1, 2, 3])))
        self.assertFalse(tr.is_same_tree(build_tree([1, 2]), build_tree([1, None, 2])))
        self.assertEqual(tree_values(tr.invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))), [4, 7, 2, 9, 6, 3, 1])

    def test_max_path_sum(self):
        self.assertEqual(tr.max_path_sum(build_tree([1, 2, 3])), 6)
        self.assertEqual(tr.max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])), 42)
        self.assertEqual(tr.max_path_sum(build_tree([-3])), -3)

    def test_level_order(self):
        self.assertEqual(tr.level_order(build_tree([3, 9, 20, None, None, 15, 7])), [[3], [9, 20], [15, 7]])
        self.assertEqual(tr.level_order(None), [])

    def test_codec(self):
        codec = tr.Codec()
        for values in ([1, 2, 3, None, None, 4, 5], [], [-1, 0, 1]):
            self.assertEqual(tree_values(codec.deserialize(codec.serialize(build_tree(values)))), values)

    def test_subtree(self):
        self.assertTrue(tr.is_subtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])))
        self.assertFalse(tr.is_subtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])))

    def test_build_from_traversals(self):
        root = tr.build_tree_pre_in([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
        self.assertEqual(tree_values(root), [3, 9, 20, None, None, 15, 7])

    def test_bst(self):
        self.assertTrue(tr.is_valid_bst(build_tree([2, 1, 3])))
        self.assertFalse(tr.is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])))
        self.assertFalse(tr.is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])))
        self.assertEqual(tr.kth_smallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 3), 3)
        root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
        self.assertEqual(tr.lowest_common_ancestor(root, find(root, 2), find(root, 8)).val, 6)
        self.assertEqual(tr.lowest_common_ancestor(root, find(root, 2), find(root, 4)).val, 2)

    def test_trie(self):
        t = tr.Trie()
        t.insert("apple")
        self.assertTrue(t.search("apple"))
        self.assertFalse(t.search("app"))
        self.assertTrue(t.startsWith("app"))
        t.insert("app")
        self.assertTrue(t.search("app"))

    def test_word_dictionary(self):
        d = tr.WordDictionary()
        for w in ("bad", "dad", "mad"):
            d.addWord(w)
        self.assertFalse(d.search("pad"))
        self.assertTrue(d.search("bad"))
        self.assertTrue(d.search(".ad"))
        self.assertTrue(d.search("b.."))
        self.assertFalse(d.search("b..."))

    def test_word_search_ii(self):
        board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
        self.assertEqual(sorted(tr.find_words(board, ["oath", "pea", "eat", "rain"])), ["eat", "oath"])
        self.assertEqual(tr.find_words([["a", "b"], ["c", "d"]], ["abcb"]), [])


class Heap(unittest.TestCase):
    def test_top_k(self):
        self.assertEqual(sorted(hp.top_k_frequent([1, 1, 1, 2, 2, 3], 2)), [1, 2])
        self.assertEqual(hp.top_k_frequent([1], 1), [1])

    def test_median_finder(self):
        m = hp.MedianFinder()
        m.addNum(1)
        m.addNum(2)
        self.assertEqual(m.findMedian(), 1.5)
        m.addNum(3)
        self.assertEqual(m.findMedian(), 2.0)
        for n in (-5, 10, 4):
            m.addNum(n)
        self.assertEqual(m.findMedian(), 2.5)


if __name__ == "__main__":
    unittest.main()
