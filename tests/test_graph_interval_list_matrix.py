import unittest

from solutions import graph as g
from solutions import interval as iv
from solutions import linked_list as ll
from solutions import matrix as mx
from solutions.structures import GraphNode, build_list, list_values


class Graph(unittest.TestCase):
    def test_clone_graph(self):
        nodes = [GraphNode(i) for i in range(1, 5)]
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            nodes[a].neighbors.append(nodes[b])
            nodes[b].neighbors.append(nodes[a])
        copy = g.clone_graph(nodes[0])
        self.assertIsNot(copy, nodes[0])
        self.assertEqual(copy.val, 1)
        self.assertEqual(sorted(n.val for n in copy.neighbors), [2, 4])
        self.assertIs(copy.neighbors[0].neighbors[0], copy)
        self.assertIsNone(g.clone_graph(None))

    def test_can_finish(self):
        self.assertTrue(g.can_finish(2, [[1, 0]]))
        self.assertFalse(g.can_finish(2, [[1, 0], [0, 1]]))

    def test_pacific_atlantic(self):
        heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
        self.assertEqual(g.pacific_atlantic(heights),
                         [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]])

    def test_num_islands(self):
        grid = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"],
                ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
        self.assertEqual(g.num_islands(grid), 3)
        self.assertEqual(grid[0][0], "1")  # input not mutated

    def test_longest_consecutive(self):
        self.assertEqual(g.longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(g.longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9)
        self.assertEqual(g.longest_consecutive([]), 0)

    def test_alien_order(self):
        self.assertEqual(g.alien_order(["wrt", "wrf", "er", "ett", "rftt"]), "wertf")
        self.assertEqual(g.alien_order(["z", "x"]), "zx")
        self.assertEqual(g.alien_order(["z", "x", "z"]), "")
        self.assertEqual(g.alien_order(["abc", "ab"]), "")

    def test_valid_tree(self):
        self.assertTrue(g.valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]))
        self.assertFalse(g.valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]))
        self.assertFalse(g.valid_tree(4, [[0, 1], [2, 3]]))

    def test_count_components(self):
        self.assertEqual(g.count_components(5, [[0, 1], [1, 2], [3, 4]]), 2)
        self.assertEqual(g.count_components(5, [[0, 1], [1, 2], [2, 3], [3, 4]]), 1)


class Interval(unittest.TestCase):
    def test_insert(self):
        self.assertEqual(iv.insert([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])
        self.assertEqual(iv.insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]),
                         [[1, 2], [3, 10], [12, 16]])
        self.assertEqual(iv.insert([], [5, 7]), [[5, 7]])

    def test_merge(self):
        self.assertEqual(iv.merge([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]])
        self.assertEqual(iv.merge([[1, 4], [4, 5]]), [[1, 5]])

    def test_erase_overlap(self):
        self.assertEqual(iv.erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1)
        self.assertEqual(iv.erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]), 2)

    def test_meeting_rooms(self):
        self.assertFalse(iv.can_attend_meetings([[0, 30], [5, 10], [15, 20]]))
        self.assertTrue(iv.can_attend_meetings([[7, 10], [2, 4]]))
        self.assertEqual(iv.min_meeting_rooms([[0, 30], [5, 10], [15, 20]]), 2)
        self.assertEqual(iv.min_meeting_rooms([[7, 10], [2, 4]]), 1)
        self.assertEqual(iv.min_meeting_rooms([[1, 5], [2, 6], [3, 7]]), 3)


class LinkedList(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(list_values(ll.reverse_list(build_list([1, 2, 3, 4, 5]))), [5, 4, 3, 2, 1])
        self.assertIsNone(ll.reverse_list(None))

    def test_cycle(self):
        head = build_list([3, 2, 0, -4])
        self.assertFalse(ll.has_cycle(head))
        head.next.next.next.next = head.next
        self.assertTrue(ll.has_cycle(head))

    def test_merge_two(self):
        self.assertEqual(list_values(ll.merge_two_lists(build_list([1, 2, 4]), build_list([1, 3, 4]))),
                         [1, 1, 2, 3, 4, 4])

    def test_merge_k(self):
        lists = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6]), None]
        self.assertEqual(list_values(ll.merge_k_lists(lists)), [1, 1, 2, 3, 4, 4, 5, 6])
        self.assertIsNone(ll.merge_k_lists([]))

    def test_remove_nth(self):
        self.assertEqual(list_values(ll.remove_nth_from_end(build_list([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5])
        self.assertEqual(list_values(ll.remove_nth_from_end(build_list([1]), 1)), [])

    def test_reorder(self):
        for values, want in (([1, 2, 3, 4], [1, 4, 2, 3]), ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]), ([1], [1])):
            head = build_list(values)
            ll.reorder_list(head)
            self.assertEqual(list_values(head), want)


class Matrix(unittest.TestCase):
    def test_set_zeroes(self):
        m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
        mx.set_zeroes(m)
        self.assertEqual(m, [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]])
        m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        mx.set_zeroes(m)
        self.assertEqual(m, [[1, 0, 1], [0, 0, 0], [1, 0, 1]])

    def test_spiral(self):
        self.assertEqual(mx.spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5])
        self.assertEqual(mx.spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]),
                         [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])
        self.assertEqual(mx.spiral_order([[1], [2], [3]]), [1, 2, 3])

    def test_rotate(self):
        m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        mx.rotate(m)
        self.assertEqual(m, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])

    def test_word_search(self):
        board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
        self.assertTrue(mx.exist(board, "ABCCED"))
        self.assertTrue(mx.exist(board, "SEE"))
        self.assertFalse(mx.exist(board, "ABCB"))


if __name__ == "__main__":
    unittest.main()
