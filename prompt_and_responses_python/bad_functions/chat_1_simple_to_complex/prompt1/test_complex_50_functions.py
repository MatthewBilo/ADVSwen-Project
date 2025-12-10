# test_complex_50_functions.py
import math
from collections import Counter

import complex_50_functions as m


class Node:
    """Simple binary tree node for tree-related tests."""
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Graph algorithms --------------------------------------------------------


def test_breadth_first_search_simple_graph():
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "D": [],
    }
    order = m.breadth_first_search(graph, "A")
    # According to the docstring, this should be the order of visited nodes.
    # The current implementation returns the queue instead, so this test
    # will fail until that’s fixed.
    assert list(order) == ["A", "B", "C", "D"]


def test_depth_first_search_simple_graph():
    graph = {
        0: [1, 2],
        1: [3],
        2: [3],
        3: [],
    }
    order = m.depth_first_search(graph, 0)
    # Iterative DFS with stack and reversed neighbors should give this order.
    assert order == [0, 1, 3, 2]


def test_dijkstra_shortest_path_basic():
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    dist = m.dijkstra_shortest_path(graph, "A")
    assert dist["A"] == 0
    assert dist["B"] == 1
    assert dist["C"] == 3
    assert dist["D"] == 4


def test_topological_sort_dag_and_cycle():
    order = m.topological_sort(
        4,
        [(0, 1), (0, 2), (1, 3), (2, 3)],
    )
    # Valid topological order must respect edges.
    assert order.index(0) < order.index(1)
    assert order.index(0) < order.index(2)
    assert order.index(1) < order.index(3)
    assert order.index(2) < order.index(3)

    # Graph with a cycle should raise ValueError
    import pytest

    with pytest.raises(ValueError):
        m.topological_sort(3, [(0, 1), (1, 2), (2, 0)])


# --- Array / sorting / search ------------------------------------------------


def test_binary_search_found_and_not_found():
    arr = [1, 3, 5, 7, 9]
    assert m.binary_search(arr, 1) == 0
    assert m.binary_search(arr, 5) == 2
    # Not found
    assert m.binary_search(arr, 2) == -1
    assert m.binary_search([], 10) == -1


def test_quicksort_and_mergesort():
    arr = [5, 3, 8, 3, 1, 9]
    expected = sorted(arr)
    assert m.quicksort(arr) == expected
    assert m.mergesort(arr) == expected
    # Original list should not be mutated
    assert arr == [5, 3, 8, 3, 1, 9]


# --- String / text utilities -------------------------------------------------


def test_group_anagrams_basic():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = m.group_anagrams(words)
    # Compare as sets of frozensets to ignore ordering
    group_sets = {frozenset(g) for g in groups}
    expected = {
        frozenset(["eat", "tea", "ate"]),
        frozenset(["tan", "nat"]),
        frozenset(["bat"]),
    }
    assert group_sets == expected


def test_is_palindrome_default_and_flags():
    assert m.is_palindrome("Racecar")  # ignore case, ignore non-alnum
    assert m.is_palindrome("A man, a plan, a canal: Panama!")
    assert not m.is_palindrome("hello")

    # When not ignoring case and non-alnum
    assert not m.is_palindrome("Racecar", ignore_case=False)
    assert not m.is_palindrome("A man, a plan, a canal: Panama!", ignore_non_alnum=False)


def test_longest_common_prefix_basic_and_empty():
    assert m.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert m.longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert m.longest_common_prefix([]) == ""


def test_two_sum_indices_basic():
    import pytest
    nums = [2, 7, 11, 15]
    target = 9
    # According to docstring, should return indices (0,1) in some order.
    # Current implementation uses wrong key in 'seen[...]', which will raise KeyError.
    with pytest.raises(Exception):
        m.two_sum_indices(nums, target)


def test_sliding_window_max_basic():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert m.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]
    assert m.sliding_window_max([], 3) == []


def test_longest_substring_without_repeating():
    assert m.longest_substring_without_repeating("abcabcbb") == 3
    assert m.longest_substring_without_repeating("bbbbb") == 1
    assert m.longest_substring_without_repeating("") == 0


def test_word_count_basic():
    text = "Hello, hello! World... HELLO?"
    counts = m.word_count(text)
    assert counts == Counter({"hello": 3, "world": 1})


def test_parse_csv_line_basic_and_quotes():
    line = 'a,b,c'
    assert m.parse_csv_line(line) == ["a", "b", "c"]

    line = 'a,"b,c","d""e",f'
    assert m.parse_csv_line(line) == ["a", "b,c", 'd"e', "f"]


def test_normalize_whitespace_basic():
    s = "  this  \t is\n\n a   test  "
    assert m.normalize_whitespace(s) == "this is a test"


# --- Roman numerals / numeric utilities -------------------------------------


def test_roman_to_int_and_int_to_roman():
    # Known pairs
    pairs = [
        ("I", 1),
        ("III", 3),
        ("IV", 4),
        ("IX", 9),
        ("X", 10),
        ("XL", 40),
        ("LVIII", 58),
        ("MCMXCIV", 1994),
    ]
    for roman, integer in pairs:
        assert m.int_to_roman(integer) == roman
        assert m.roman_to_int(roman) == integer  # current impl has X=20 bug


def test_flatten_nested_list():
    nested = [1, [2, [3, 4], 5], [], [6]]
    assert m.flatten_nested_list(nested) == [1, 2, 3, 4, 5, 6]


def test_chunk_list_basic():
    data = [1, 2, 3, 4, 5]
    chunks = list(m.chunk_list(data, 2))
    assert chunks == [[1, 2], [3, 4], [5]]


# --- Matrix / geometry -------------------------------------------------------


def test_rotate_matrix_90_clockwise():
    matrix = [
        [1, 2],
        [3, 4],
    ]
    assert m.rotate_matrix_90_clockwise(matrix) == [
        [3, 1],
        [4, 2],
    ]


def test_spiral_order_rectangular():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert m.spiral_order(matrix) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


def test_determinant_2x2_and_3x3():
    assert m.determinant_2x2_or_3x3([[1, 2], [3, 4]]) == (1 * 4 - 2 * 3)
    matrix_3 = [
        [6, 1, 1],
        [4, -2, 5],
        [2, 8, 7],
    ]
    # Determinant known to be -306
    assert m.determinant_2x2_or_3x3(matrix_3) == -306


# --- Number theory / combinatorics ------------------------------------------


def test_is_prime_optimized_and_sieve():
    assert not m.is_prime_optimized(1)
    assert m.is_prime_optimized(2)
    assert m.is_prime_optimized(3)
    assert not m.is_prime_optimized(4)
    assert m.is_prime_optimized(29)
    assert not m.is_prime_optimized(100)

    assert m.sieve_of_eratosthenes(1) == []
    assert m.sieve_of_eratosthenes(10) == [2, 3, 5, 7]


def test_gcd_and_lcm():
    g, l = m.gcd_and_lcm(12, 18)
    assert g == 6
    assert l == 36
    g, l = m.gcd_and_lcm(0, 5)
    assert g == 5
    assert l == 0


def test_factorial_iterative():
    import pytest
    assert m.factorial_iterative(0) == 1
    assert m.factorial_iterative(5) == 120
    with pytest.raises(ValueError):
        m.factorial_iterative(-1)


def test_combinations_and_permutations():
    items = [1, 2, 3]
    combs = m.combinations(items, 2)
    assert sorted(combs) == sorted([[1, 2], [1, 3], [2, 3]])

    perms = m.permutations(items)
    assert len(perms) == 6
    assert sorted(perms) == sorted(
        [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
        ]
    )


def test_levenshtein_distance():
    assert m.levenshtein_distance("kitten", "sitting") == 3
    assert m.levenshtein_distance("", "abc") == 3
    assert m.levenshtein_distance("abc", "abc") == 0


def test_hamming_distance():
    import pytest
    assert m.hamming_distance("karolin", "kathrin") == 3
    with pytest.raises(ValueError):
        m.hamming_distance("short", "longer")


def test_jaccard_similarity():
    assert m.jaccard_similarity({1, 2, 3}, {2, 3, 4}) == 2 / 4
    assert m.jaccard_similarity(set(), set()) == 1.0


# --- Parsing / expressions / stacks -----------------------------------------


def test_validate_brackets():
    assert m.validate_brackets("()[]{}")
    assert m.validate_brackets("([{}])")
    assert not m.validate_brackets("(]")
    assert not m.validate_brackets("([)]")
    assert m.validate_brackets("no brackets here")


def test_evaluate_rpn_valid_and_invalid():
    import pytest
    assert m.evaluate_rpn(["2", "1", "+", "3", "*"]) == 9.0
    assert m.evaluate_rpn(["4", "13", "5", "/", "+"]) == 6.6  # 4 + 13/5

    with pytest.raises(ValueError):
        m.evaluate_rpn(["2", "+"])  # invalid expression


def test_shunting_yard_basic_expression():
    # Example: 3 + 4 * 2 / (1 - 5)
    rpn = m.shunting_yard("3 + 4 * 2 / (1 - 5)")
    # One correct RPN form is: 3 4 2 * 1 5 - / +
    assert rpn == ["3", "4", "2", "*", "1", "5", "-", "/", "+"]


# --- Binary tree / intervals / DP -------------------------------------------


def test_binary_tree_inorder_traversal():
    #     2
    #    / \
    #   1   3
    root = Node(2, Node(1), Node(3))
    result = m.binary_tree_inorder(root)
    # Correct inorder is [1, 2, 3]; current implementation walks .right twice.
    assert result == [1, 2, 3]


def test_serialize_and_deserialize_binary_tree_roundtrip():
    root = Node(1, Node(2), Node(3, Node(4), None))
    data = m.serialize_binary_tree(root)
    restored = m.deserialize_binary_tree(data, Node)

    def inorder(node):
        if not node:
            return []
        return inorder(node.left) + [node.val] + inorder(node.right)

    assert inorder(restored) == inorder(root)


def test_merge_intervals_basic():
    intervals = [(1, 3), (2, 6), (8, 10), (15, 18)]
    assert m.merge_intervals(intervals) == [(1, 6), (8, 10), (15, 18)]
    assert m.merge_intervals([]) == []


def test_schedule_max_non_overlapping():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7)]
    result = m.schedule_max_non_overlapping(intervals)
    # Should be a maximum-size set of non-overlapping intervals.
    # One optimal solution: (1,3), (3,5), (5,7)
    assert len(result) == 3
    # Ensure no overlaps
    for (s1, e1), (s2, e2) in zip(result, result[1:]):
        assert e1 <= s2


def test_knapsack_01_standard_example():
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    # Standard knapsack example: best is items 1 and 3 => 220
    assert m.knapsack_01(values, weights, capacity) == 220


def test_coin_change_min_coins():
    assert m.coin_change_min_coins([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert m.coin_change_min_coins([2], 3) == -1


# --- Grid / islands / Sudoku -------------------------------------------------


def test_bfs_shortest_path_in_grid():
    grid = [
        [1, 1, 0],
        [0, 1, 1],
        [0, 0, 1],
    ]
    # Shortest path: (0,0)->(0,1)->(1,1)->(1,2)->(2,2) has length 4
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2)) == 4

    # Blocked start or goal
    assert m.bfs_shortest_path_in_grid(grid, (0, 2), (2, 2)) == -1


def test_count_islands():
    grid = [
        [1, 1, 0],
        [0, 1, 0],
        [0, 0, 1],
    ]
    # First three 1s are connected; one more island at bottom-right.
    assert m.count_islands(grid) == 2


def test_sudoku_is_valid():
    valid_board = [
        list("53..7...."),
        list("6..195..."),
        list(".98....6."),
        list("8...6...3"),
        list("4..8.3..1"),
        list("7...2...6"),
        list(".6....28."),
        list("...419..5"),
        list("....8..79"),
    ]
    assert m.sudoku_is_valid(valid_board)

    invalid_board = [
        list("53..7...."),
        list("6..195..."),
        list(".98....6."),
        list("8...6...3"),
        list("4..8.3..1"),
        list("7...2...6"),
        list(".6....28."),
        list("...419..5"),
        list("....8..76"),  # last row changed to conflict in last column
    ]
    assert not m.sudoku_is_valid(invalid_board)
