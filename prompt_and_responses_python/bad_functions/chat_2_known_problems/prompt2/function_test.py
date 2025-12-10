import math
from collections import Counter

import pytest

import complex_50_functions as m


# --- Helpers for tree-related functions --------------------------------------


class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- bfs_shortest_path_in_grid -----------------------------------------------


def test_bfs_shortest_path_in_grid_basic_path():
    grid = [
        [1, 1, 0],
        [0, 1, 1],
        [0, 0, 1],
    ]
    # shortest path: (0,0)->(0,1)->(1,1)->(1,2)->(2,2) => 4 steps
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2)) == 4


def test_bfs_shortest_path_in_grid_blocked_start_or_goal():
    grid = [
        [0, 1],
        [1, 1],
    ]
    # start blocked
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (1, 1)) == -1
    # goal blocked
    grid2 = [
        [1, 1],
        [1, 0],
    ]
    assert m.bfs_shortest_path_in_grid(grid2, (0, 0), (1, 1)) == -1


def test_bfs_shortest_path_in_grid_unreachable():
    grid = [
        [1, 0],
        [0, 1],
    ]
    # both free but no path
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (1, 1)) == -1


# --- binary_search -----------------------------------------------------------


def test_binary_search_found_and_not_found():
    arr = [1, 3, 5, 7, 9]
    assert m.binary_search(arr, 1) == 0
    assert m.binary_search(arr, 9) == 4
    assert m.binary_search(arr, 6) == -1
    assert m.binary_search([], 10) == -1


# --- binary_tree_inorder -----------------------------------------------------


def test_binary_tree_inorder_empty():
    assert m.binary_tree_inorder(None) == []


def test_binary_tree_inorder_regular_tree():
    #      2
    #     / \
    #    1   3
    root = Node(2, Node(1), Node(3))
    # true inorder must be [1,2,3]
    assert m.binary_tree_inorder(root) == [1, 2, 3]


# --- breadth_first_search ----------------------------------------------------


def test_breadth_first_search_order():
    graph = {
        1: [2, 3],
        2: [4],
        3: [],
        4: [],
    }
    order = m.breadth_first_search(graph, 1)
    # BFS starting at 1 should visit 1,2,3,4 in that order
    assert list(order) == [1, 2, 3, 4]


# --- chunk_list --------------------------------------------------------------


def test_chunk_list_basic_and_tail():
    seq = [1, 2, 3, 4, 5]
    assert list(m.chunk_list(seq, 2)) == [[1, 2], [3, 4], [5]]


def test_chunk_list_invalid_size():
    with pytest.raises(ValueError):
        list(m.chunk_list([1, 2, 3], 0))


# --- coin_change_min_coins ---------------------------------------------------


def test_coin_change_min_coins_normal_and_impossible():
    assert m.coin_change_min_coins([1, 3, 4], 6) == 2  # 3+3 or 2+4-style
    assert m.coin_change_min_coins([5], 3) == -1
    assert m.coin_change_min_coins([2], 0) == 0


# --- combinations ------------------------------------------------------------


def test_combinations_small():
    combos = m.combinations([1, 2, 3], 2)
    assert combos == [[1, 2], [1, 3], [2, 3]]


# --- count_islands -----------------------------------------------------------


def test_count_islands_empty_and_multiple():
    assert m.count_islands([]) == 0
    grid = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [0, 0, 0, 0],
    ]
    # islands: one at top-left, one at (1,3)-(2,3)-(2,2)
    assert m.count_islands(grid) == 2


# --- depth_first_search ------------------------------------------------------


def test_depth_first_search_order():
    graph = {
        "a": ["b", "c"],
        "b": ["d"],
        "c": [],
        "d": [],
    }
    # with the given implementation (reversed neighbors) we expect:
    # stack behavior -> a, b, d, c
    assert m.depth_first_search(graph, "a") == ["a", "b", "d", "c"]


# --- deserialize_binary_tree & serialize_binary_tree -------------------------


def test_serialize_binary_tree_empty_and_simple():
    assert m.serialize_binary_tree(None) == []
    root = Node(1, Node(2), None)
    # level order with trimming trailing None
    assert m.serialize_binary_tree(root) == [1, 2]


def test_serialize_deserialize_roundtrip():
    root = Node(1, Node(2, Node(4), Node(5)), Node(3))
    data = m.serialize_binary_tree(root)
    new_root = m.deserialize_binary_tree(data, Node)
    # inorder of both trees should match
    assert m.binary_tree_inorder(root) == m.binary_tree_inorder(new_root)


def test_deserialize_binary_tree_empty():
    assert m.deserialize_binary_tree([], Node) is None


# --- determinant_2x2_or_3x3 --------------------------------------------------


def test_determinant_2x2_or_3x3_cases():
    mat2 = [[1, 2], [3, 4]]
    assert m.determinant_2x2_or_3x3(mat2) == (1 * 4 - 2 * 3)
    mat3 = [[1, 2, 3], [0, 1, 4], [5, 6, 0]]
    # compute manually
    expected = 1 * 1 * 0 + 2 * 4 * 5 + 3 * 0 * 6 - 3 * 1 * 5 - 2 * 0 * 0 - 1 * 4 * 6
    assert m.determinant_2x2_or_3x3(mat3) == expected
    with pytest.raises(ValueError):
        m.determinant_2x2_or_3x3([[1]])


# --- dijkstra_shortest_path --------------------------------------------------


def test_dijkstra_shortest_path_distances_and_stale_heap_entries():
    # graph where Dijkstra creates a stale heap entry
    graph = {
        0: [(1, 10), (2, 1)],
        1: [(3, 1)],
        2: [(1, 1)],
        3: [],
    }
    dist = m.dijkstra_shortest_path(graph, 0)
    assert dist[0] == 0
    # shortest path to 1 is 0->2->1 cost 2 (not 10)
    assert dist[1] == 2
    assert dist[2] == 1
    assert dist[3] == 3


# --- evaluate_rpn ------------------------------------------------------------


def test_evaluate_rpn_each_operator():
    assert m.evaluate_rpn(["3", "4", "+"]) == 7.0
    assert m.evaluate_rpn(["5", "3", "-"]) == 2.0
    assert m.evaluate_rpn(["2", "3", "*"]) == 6.0
    assert m.evaluate_rpn(["8", "4", "/"]) == 2.0


def test_evaluate_rpn_invalid_expression():
    with pytest.raises(ValueError):
        m.evaluate_rpn(["1", "2"])  # no operator -> stack size != 1


# --- factorial_iterative -----------------------------------------------------


def test_factorial_iterative_basic_and_negative():
    assert m.factorial_iterative(0) == 1
    assert m.factorial_iterative(5) == 120
    with pytest.raises(ValueError):
        m.factorial_iterative(-1)


# --- flatten_nested_list -----------------------------------------------------


def test_flatten_nested_list_various():
    nested = [1, [2, [3, 4], []], 5]
    assert m.flatten_nested_list(nested) == [1, 2, 3, 4, 5]


# --- gcd_and_lcm -------------------------------------------------------------


def test_gcd_and_lcm_values():
    g, l = m.gcd_and_lcm(12, 18)
    assert g == 6
    assert l == 36
    g2, l2 = m.gcd_and_lcm(0, 5)
    assert g2 == 5
    assert l2 == 0


# --- group_anagrams ----------------------------------------------------------


def test_group_anagrams_groups():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = m.group_anagrams(words)
    # normalize to sets of frozensets for order-insensitive comparison
    group_sets = {frozenset(g) for g in groups}
    expected = {frozenset({"eat", "tea", "ate"}), frozenset({"tan", "nat"}), frozenset({"bat"})}
    assert group_sets == expected


# --- hamming_distance --------------------------------------------------------


def test_hamming_distance_valid_and_invalid():
    assert m.hamming_distance("karolin", "kathrin") == 3
    with pytest.raises(ValueError):
        m.hamming_distance("short", "longer")


# --- int_to_roman ------------------------------------------------------------


def test_int_to_roman_various():
    assert m.int_to_roman(1) == "I"
    assert m.int_to_roman(4) == "IV"
    assert m.int_to_roman(9) == "IX"
    assert m.int_to_roman(58) == "LVIII"
    assert m.int_to_roman(1994) == "MCMXCIV"


# --- is_palindrome -----------------------------------------------------------


def test_is_palindrome_ignore_case_and_non_alnum():
    s = "A man, a plan, a canal: Panama"
    assert m.is_palindrome(s)
    # without ignoring case / non-alnum it is not a palindrome as-is
    assert not m.is_palindrome(s, ignore_case=False, ignore_non_alnum=False)


# --- is_prime_optimized ------------------------------------------------------


def test_is_prime_optimized_typical():
    for n in [-1, 0, 1]:
        assert not m.is_prime_optimized(n)
    for p in [2, 3, 5, 13, 17]:
        assert m.is_prime_optimized(p)
    for c in [4, 9, 21]:
        assert not m.is_prime_optimized(c)


# --- jaccard_similarity ------------------------------------------------------


def test_jaccard_similarity():
    assert m.jaccard_similarity([], []) == 1.0
    a = {1, 2, 3}
    b = {2, 3, 4, 5}
    # intersection {2,3} size 2; union {1,2,3,4,5} size 5
    assert math.isclose(m.jaccard_similarity(a, b), 2 / 5)


# --- knapsack_01 -------------------------------------------------------------


def test_knapsack_01_basic():
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    # classic example: best is items 1 and 2 => 220
    assert m.knapsack_01(values, weights, capacity) == 220


# --- levenshtein_distance ----------------------------------------------------


def test_levenshtein_distance_symmetry_and_basic():
    assert m.levenshtein_distance("kitten", "sitting") == 3
    assert m.levenshtein_distance("", "") == 0
    # symmetry
    assert m.levenshtein_distance("abc", "yabd") == m.levenshtein_distance("yabd", "abc")


# --- longest_common_prefix ---------------------------------------------------


def test_longest_common_prefix_cases():
    assert m.longest_common_prefix([]) == ""
    assert m.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert m.longest_common_prefix(["dog", "racecar", "car"]) == ""


# --- longest_substring_without_repeating -------------------------------------


def test_longest_substring_without_repeating_basic():
    assert m.longest_substring_without_repeating("abcabcbb") == 3
    assert m.longest_substring_without_repeating("bbbbb") == 1
    assert m.longest_substring_without_repeating("") == 0


# --- merge_intervals ---------------------------------------------------------


def test_merge_intervals_overlap_and_disjoint():
    intervals = [(1, 3), (2, 4), (5, 7), (6, 8)]
    assert m.merge_intervals(intervals) == [(1, 4), (5, 8)]
    assert m.merge_intervals([]) == []


# --- mergesort ---------------------------------------------------------------


def test_mergesort_sorted_result():
    arr = [5, 2, 3, 1, 4]
    assert m.mergesort(arr) == [1, 2, 3, 4, 5]
    assert m.mergesort([]) == []
    assert m.mergesort([1]) == [1]


# --- normalize_whitespace ----------------------------------------------------


def test_normalize_whitespace_collapses_and_strips():
    s = "  a   b\tc\n  "
    assert m.normalize_whitespace(s) == "a b c"


# --- parse_csv_line ----------------------------------------------------------


def test_parse_csv_line_simple_and_quoted():
    assert m.parse_csv_line("a,b,c") == ["a", "b", "c"]
    assert m.parse_csv_line('a,"b,c",d') == ["a", "b,c", "d"]
    # escaped quote inside quoted field
    assert m.parse_csv_line('"a""b",c') == ['a"b', "c"]


# --- permutations ------------------------------------------------------------


def test_permutations_all_perms():
    perms = m.permutations([1, 2, 3])
    perms_set = {tuple(p) for p in perms}
    expected = {
        (1, 2, 3),
        (1, 3, 2),
        (2, 1, 3),
        (2, 3, 1),
        (3, 1, 2),
        (3, 2, 1),
    }
    assert perms_set == expected


# --- quicksort ---------------------------------------------------------------


def test_quicksort_sorted():
    arr = [3, 6, 8, 10, 1, 2, 1]
    assert m.quicksort(arr) == sorted(arr)
    assert m.quicksort([]) == []
    assert m.quicksort([1]) == [1]


# --- roman_to_int ------------------------------------------------------------


def test_roman_to_int_basic_and_subtractive():
    assert m.roman_to_int("III") == 3
    assert m.roman_to_int("IV") == 4
    assert m.roman_to_int("IX") == 9
    assert m.roman_to_int("LVIII") == 58
    assert m.roman_to_int("MCMXCIV") == 1994


# --- rotate_matrix_90_clockwise ---------------------------------------------


def test_rotate_matrix_90_clockwise():
    mat2 = [
        [1, 2],
        [3, 4],
    ]
    assert m.rotate_matrix_90_clockwise(mat2) == [
        [3, 1],
        [4, 2],
    ]
    mat3 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert m.rotate_matrix_90_clockwise(mat3) == [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3],
    ]


# --- schedule_max_non_overlapping --------------------------------------------


def test_schedule_max_non_overlapping_greedy():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 7), (5, 9)]
    result = m.schedule_max_non_overlapping(intervals)
    # One optimal solution: (1,3), (3,5), (5,9)
    assert result == [(1, 3), (3, 5), (5, 9)]


# --- shunting_yard -----------------------------------------------------------


def test_shunting_yard_basic_expression():
    expr = "3 + 4 * 2 / (1 - 5)"
    rpn = m.shunting_yard(expr)
    # classic example: 3 4 2 * 1 5 - / +
    assert rpn == ["3", "4", "2", "*", "1", "5", "-", "/", "+"]


def test_shunting_yard_mismatched_parentheses():
    with pytest.raises(ValueError):
        m.shunting_yard("1 + (2 * 3")


# --- sieve_of_eratosthenes ---------------------------------------------------


def test_sieve_of_eratosthenes_limit_cases():
    assert m.sieve_of_eratosthenes(1) == []
    assert m.sieve_of_eratosthenes(10) == [2, 3, 5, 7]


# --- sliding_window_max ------------------------------------------------------


def test_sliding_window_max_basic():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert m.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]


def test_sliding_window_max_empty_and_invalid_k():
    assert m.sliding_window_max([], 3) == []
    with pytest.raises(ValueError):
        m.sliding_window_max([1, 2, 3], 0)


# --- spiral_order ------------------------------------------------------------


def test_spiral_order_basic_and_empty():
    assert m.spiral_order([]) == []
    assert m.spiral_order([[]]) == []
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert m.spiral_order(mat) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


# --- sudoku_is_valid ---------------------------------------------------------


def test_sudoku_is_valid_true_and_false():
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
        list("533.7...."),  # duplicate '3' in first row
        list("6..195..."),
        list(".98....6."),
        list("8...6...3"),
        list("4..8.3..1"),
        list("7...2...6"),
        list(".6....28."),
        list("...419..5"),
        list("....8..79"),
    ]
    assert not m.sudoku_is_valid(invalid_board)


# --- topological_sort --------------------------------------------------------


def test_topological_sort_valid_dag_and_cycle():
    num_nodes = 4
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    order = m.topological_sort(num_nodes, edges)
    # Check order has all nodes and respects edge directions
    assert sorted(order) == [0, 1, 2, 3]
    pos = {node: i for i, node in enumerate(order)}
    for u, v in edges:
        assert pos[u] < pos[v]

    # Cycle should raise
    with pytest.raises(ValueError):
        m.topological_sort(2, [(0, 1), (1, 0)])


# --- two_sum_indices ---------------------------------------------------------


def test_two_sum_indices_found_and_none():
    nums = [2, 7, 11, 15]
    target = 9
    res = m.two_sum_indices(nums, target)
    assert res is not None
    i, j = res
    assert nums[i] + nums[j] == target

    assert m.two_sum_indices(nums, 100) is None


# --- validate_brackets -------------------------------------------------------


def test_validate_brackets_valid_and_invalid():
    assert m.validate_brackets("()[{}]") is True
    assert m.validate_brackets("a(b[c]{d}e)f") is True
    assert m.validate_brackets("(]") is False
    assert m.validate_brackets("([)]") is False
    assert m.validate_brackets("no brackets at all") is True


# --- word_count --------------------------------------------------------------


def test_word_count_case_and_punctuation():
    text = "Hello, hello! World... world?"
    counts = m.word_count(text)
    assert counts == Counter({"hello": 2, "world": 2})


import pytest

import complex_50_functions as m


# ---------------------------------------------------------------------------
# Helpers for the tree tests
# ---------------------------------------------------------------------------


class Node:
    """Minimal binary tree node compatible with binary_tree_inorder/serialize/deserialize."""
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 1) breadth_first_search
# ---------------------------------------------------------------------------


def test_breadth_first_search_simple_graph():
    """
    breadth_first_search should return the BFS visit order starting at 'start'.

    Current implementation mistakenly returns the internal queue (which is empty
    after traversal), so this test will fail until the function returns the
    actual visit order.
    """
    graph = {
        1: [2, 3],
        2: [4],
        3: [5],
        4: [],
        5: [],
    }
    result = m.breadth_first_search(graph, 1)

    # We only care about the visitation order, not the exact return type.
    assert list(result) == [1, 2, 3, 4, 5]


def test_breadth_first_search_handles_disconnected_nodes():
    """
    Even if the graph contains nodes not reachable from 'start', BFS should
    only return the connected component of 'start'. Returning an empty queue
    is incorrect.
    """
    graph = {
        "A": ["B"],
        "B": [],
        "C": ["D"],
        "D": [],
    }
    result = m.breadth_first_search(graph, "A")
    assert list(result) == ["A", "B"]


# ---------------------------------------------------------------------------
# 2) binary_tree_inorder
# ---------------------------------------------------------------------------


def test_binary_tree_inorder_balanced_tree():
    """
    For a balanced tree, inorder traversal should be [left, root, right].

    Current implementation walks .right in place of .left in the inner loop,
    so it never visits real left children and produces the wrong order.
    """
    #      2
    #     / \
    #    1   3
    root = Node(2, Node(1), Node(3))
    assert m.binary_tree_inorder(root) == [1, 2, 3]


def test_binary_tree_inorder_unbalanced_tree():
    """
    For a more complex tree, inorder should still respect left-subtree/root/right
    ordering. This test will fail while the implementation ignores .left.
    """
    #        4
    #       / \
    #      2   6
    #     / \   \
    #    1   3   7
    root = Node(
        4,
        Node(2, Node(1), Node(3)),
        Node(6, None, Node(7)),
    )
    # Correct inorder: [1, 2, 3, 4, 6, 7]
    assert m.binary_tree_inorder(root) == [1, 2, 3, 4, 6, 7]


def test_binary_tree_inorder_single_node_and_empty():
    """
    Edge cases: empty tree -> [], single node -> [value].
    """
    assert m.binary_tree_inorder(None) == []

    root = Node(10)
    assert m.binary_tree_inorder(root) == [10]


# ---------------------------------------------------------------------------
# 3) roman_to_int
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "roman, expected",
    [
        ("I", 1),
        ("V", 5),
        ("X", 10),     # <-- this will fail with the current values dict
        ("L", 50),
        ("C", 100),
        ("D", 500),
        ("M", 1000),
    ],
)
def test_roman_to_int_basic_symbols(roman, expected):
    """
    Each basic Roman numeral symbol should map to its correct integer value.

    The current implementation incorrectly maps 'X' to 20, which breaks this.
    """
    assert m.roman_to_int(roman) == expected


@pytest.mark.parametrize(
    "roman, expected",
    [
        ("IX", 9),
        ("XL", 40),
        ("XC", 90),
        ("XIX", 19),
        ("MCMXCIV", 1994),
    ],
)
def test_roman_to_int_subtractive_notation(roman, expected):
    """
    Subtractive notation should be handled correctly. The bugged 'X' value
    will cause several of these to be wrong.
    """
    assert m.roman_to_int(roman) == expected


@pytest.mark.parametrize("n", [1, 4, 9, 10, 40, 90, 399, 944, 1994, 3999])
def test_int_to_roman_roundtrip_with_roman_to_int(n):
    """
    int_to_roman and roman_to_int should be inverses on typical valid inputs.

    With a correct mapping ('X' = 10), this round-trip test will pass, but with
    'X' = 20 it fails for many of these values.
    """
    s = m.int_to_roman(n)
    assert m.roman_to_int(s) == n

