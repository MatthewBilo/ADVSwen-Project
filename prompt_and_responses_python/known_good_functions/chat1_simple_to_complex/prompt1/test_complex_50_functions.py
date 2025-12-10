# Can you generate tests for this code?
# The complex_python_function.py file was uploaded. 
import math
import pytest

import complex_50_functions as m


# ---------------------------------------------------------------------------
# Graph algorithms
# ---------------------------------------------------------------------------

def test_breadth_first_search_simple():
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "D": [],
    }
    order = m.breadth_first_search(graph, "A")
    assert order == ["A", "B", "C", "D"]


def test_depth_first_search_iterative_order():
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D"],
        "D": [],
    }
    # With the reversed-neighbors logic, the expected order is A, B, D, C
    order = m.depth_first_search(graph, "A")
    assert order == ["A", "B", "D", "C"]


def test_dijkstra_shortest_path_small_graph():
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [],
    }
    dist = m.dijkstra_shortest_path(graph, 0)
    assert dist == {
        0: 0,
        2: 1,
        1: 3,  # via 0 -> 2 -> 1
        3: 4,  # via 0 -> 2 -> 1 -> 3
    }


def test_topological_sort_valid_dag():
    num_nodes = 4
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    order = m.topological_sort(num_nodes, edges)

    # Check it's a permutation of all nodes
    assert sorted(order) == [0, 1, 2, 3]

    # Check topological property
    pos = {node: i for i, node in enumerate(order)}
    for u, v in edges:
        assert pos[u] < pos[v]


def test_topological_sort_raises_on_cycle():
    # 0 -> 1 -> 0 creates a cycle
    with pytest.raises(ValueError):
        m.topological_sort(2, [(0, 1), (1, 0)])


# ---------------------------------------------------------------------------
# Searching & sorting
# ---------------------------------------------------------------------------

def test_binary_search_found_and_not_found():
    arr = [1, 3, 5, 7, 9]
    assert m.binary_search(arr, 1) == 0
    assert m.binary_search(arr, 9) == 4
    assert m.binary_search(arr, 4) == -1


def test_quicksort_and_mergesort_match_builtin_sorted():
    data = [3, 1, 4, 1, 5, 9, 2]
    expected = sorted(data)
    assert m.quicksort(data) == expected
    assert m.mergesort(data) == expected


# ---------------------------------------------------------------------------
# String / array utilities
# ---------------------------------------------------------------------------

def test_group_anagrams_basic():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = m.group_anagrams(words)

    # Normalize for comparison (sort words in each group, then sort groups)
    normalized = sorted([tuple(sorted(g)) for g in groups])
    expected = sorted([
        ("ate", "eat", "tea"),
        ("nat", "tan"),
        ("bat",),
    ])
    assert normalized == expected


def test_is_palindrome_with_normalization():
    assert m.is_palindrome("A man, a plan, a canal: Panama")
    assert not m.is_palindrome("This is not a palindrome")


def test_longest_common_prefix_basic_and_empty():
    assert m.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert m.longest_common_prefix([]) == ""


def test_two_sum_indices_valid_and_none():
    nums = [2, 7, 11, 15]
    target = 9
    i, j = m.two_sum_indices(nums, target)
    assert nums[i] + nums[j] == target

    # No solution
    assert m.two_sum_indices([1, 2, 3], 100) is None


def test_sliding_window_max_basic_and_empty():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert m.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]
    assert m.sliding_window_max([], 3) == []


def test_sliding_window_max_invalid_k():
    with pytest.raises(ValueError):
        m.sliding_window_max([1, 2, 3], 0)


def test_longest_substring_without_repeating():
    assert m.longest_substring_without_repeating("abcabcbb") == 3  # "abc"
    assert m.longest_substring_without_repeating("bbbbb") == 1     # "b"
    assert m.longest_substring_without_repeating("") == 0


def test_word_count_simple():
    text = "Hello, hello! World... world?"
    counts = m.word_count(text)
    assert counts["hello"] == 2
    assert counts["world"] == 2
    assert "!" not in counts


def test_parse_csv_line_with_quotes_and_commas():
    line = 'a,"b,c","d""e"'
    fields = m.parse_csv_line(line)
    assert fields == ["a", "b,c", 'd"e']


def test_normalize_whitespace_basic():
    s = "  hello   world\n\t!  "
    assert m.normalize_whitespace(s) == "hello world !"


def test_roman_int_roundtrip():
    pairs = [
        (1, "I"),
        (4, "IV"),
        (9, "IX"),
        (58, "LVIII"),
        (1994, "MCMXCIV"),
    ]
    for num, roman in pairs:
        assert m.int_to_roman(num) == roman
        assert m.roman_to_int(roman) == num


# ---------------------------------------------------------------------------
# Lists / matrices / combinatorics
# ---------------------------------------------------------------------------

def test_flatten_nested_list_arbitrary_depth():
    nested = [1, [2, [3, 4], 5], [], [6, [7]]]
    assert m.flatten_nested_list(nested) == [1, 2, 3, 4, 5, 6, 7]


def test_chunk_list_basic_and_error():
    data = [0, 1, 2, 3, 4, 5, 6]
    chunks = list(m.chunk_list(data, 3))
    assert chunks == [[0, 1, 2], [3, 4, 5], [6]]

    with pytest.raises(ValueError):
        list(m.chunk_list(data, 0))


def test_factorial_iterative_values_and_error():
    assert m.factorial_iterative(0) == 1
    assert m.factorial_iterative(5) == 120
    with pytest.raises(ValueError):
        m.factorial_iterative(-1)


def test_sieve_of_eratosthenes_limits():
    assert m.sieve_of_eratosthenes(1) == []
    assert m.sieve_of_eratosthenes(10) == [2, 3, 5, 7]


def test_is_prime_optimized_cases():
    assert m.is_prime_optimized(2)
    assert m.is_prime_optimized(3)
    assert not m.is_prime_optimized(1)
    assert not m.is_prime_optimized(15)
    assert m.is_prime_optimized(29)


def test_determinant_2x2_and_3x3_and_error():
    mat2 = [[1, 2], [3, 4]]
    assert m.determinant_2x2_or_3x3(mat2) == -2

    mat3 = [[1, 0, 0],
            [0, 1, 0],
            [0, 0, 1]]
    assert m.determinant_2x2_or_3x3(mat3) == 1

    with pytest.raises(ValueError):
        m.determinant_2x2_or_3x3([[1]])


def test_gcd_and_lcm_basic():
    g, l = m.gcd_and_lcm(6, 8)
    assert g == 2
    assert l == 24

    g0, l0 = m.gcd_and_lcm(0, 5)
    assert g0 == 5
    assert l0 == 0


def test_rotate_matrix_90_clockwise():
    mat = [
        [1, 2],
        [3, 4],
    ]
    assert m.rotate_matrix_90_clockwise(mat) == [
        [3, 1],
        [4, 2],
    ]


def test_spiral_order_3x3_and_empty():
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert m.spiral_order(mat) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert m.spiral_order([]) == []


def test_permutations_of_three():
    perms = m.permutations([1, 2, 3])
    as_set = {tuple(p) for p in perms}
    expected = {
        (1, 2, 3),
        (1, 3, 2),
        (2, 1, 3),
        (2, 3, 1),
        (3, 1, 2),
        (3, 2, 1),
    }
    assert as_set == expected


def test_combinations_choose_two():
    combs = m.combinations([1, 2, 3], 2)
    assert sorted(combs) == [[1, 2], [1, 3], [2, 3]]


# ---------------------------------------------------------------------------
# String distances & similarities
# ---------------------------------------------------------------------------

def test_levenshtein_distance_basic():
    assert m.levenshtein_distance("kitten", "sitting") == 3
    assert m.levenshtein_distance("abc", "abc") == 0


def test_hamming_distance_basic_and_error():
    assert m.hamming_distance("karolin", "kathrin") == 3
    with pytest.raises(ValueError):
        m.hamming_distance("short", "longer")


def test_jaccard_similarity_examples():
    assert m.jaccard_similarity({1, 2, 3}, {2, 3, 4}) == pytest.approx(2 / 4)
    assert m.jaccard_similarity(set(), set()) == 1.0


# ---------------------------------------------------------------------------
# Bracket validation & expression handling
# ---------------------------------------------------------------------------

def test_validate_brackets_various():
    assert m.validate_brackets("([]){}")
    assert not m.validate_brackets("(]")
    assert not m.validate_brackets("(((")


def test_evaluate_rpn_basic():
    assert m.evaluate_rpn(["2", "1", "+", "3", "*"]) == 9.0
    result = m.evaluate_rpn(["4", "13", "5", "/", "+"])
    assert result == pytest.approx(6.6)


def test_shunting_yard_to_rpn_and_mismatched_parentheses():
    expr = "3 + 4 * 2 / ( 1 - 5 )"
    rpn = m.shunting_yard(expr)
    assert rpn == ["3", "4", "2", "*", "1", "5", "-", "/", "+"]

    with pytest.raises(ValueError):
        m.shunting_yard("(1 + 2")


# ---------------------------------------------------------------------------
# Binary tree helpers
# ---------------------------------------------------------------------------

class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def test_binary_tree_inorder_and_serialize_deserialize_roundtrip():
    # Build a small tree:   1
    #                      / \
    #                     2   3
    root = Node(1, Node(2), Node(3))

    assert m.binary_tree_inorder(root) == [2, 1, 3]

    data = m.serialize_binary_tree(root)
    restored = m.deserialize_binary_tree(data, Node)
    assert m.binary_tree_inorder(restored) == [2, 1, 3]

    # Also check that empty tree serializes to []
    assert m.serialize_binary_tree(None) == []


# ---------------------------------------------------------------------------
# Interval & scheduling algorithms
# ---------------------------------------------------------------------------

def test_merge_intervals_basic_and_empty():
    intervals = [(1, 3), (2, 4), (5, 7), (6, 8)]
    merged = m.merge_intervals(intervals)
    assert merged == [(1, 4), (5, 8)]

    assert m.merge_intervals([]) == []


def test_schedule_max_non_overlapping_basic():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 6)]
    scheduled = m.schedule_max_non_overlapping(intervals)
    assert scheduled == [(1, 3), (3, 5)]


def test_knapsack_01_classic_example():
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    # Classic answer is 220 (items with values 100 and 120)
    assert m.knapsack_01(values, weights, capacity) == 220


def test_coin_change_min_coins_basic():
    assert m.coin_change_min_coins([1, 2, 5], 11) == 3
    assert m.coin_change_min_coins([2], 3) == -1


# ---------------------------------------------------------------------------
# Grid BFS / islands / Sudoku
# ---------------------------------------------------------------------------

def test_bfs_shortest_path_in_grid_simple_and_blocked():
    grid = [
        [1, 1, 1],
        [0, 1, 0],
        [1, 1, 1],
    ]
    # Shortest path from (0,0) to (2,2) is 4 steps:
    # (0,0)->(0,1)->(1,1)->(2,1)->(2,2)
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2)) == 4

    # Start or goal blocked
    blocked_grid = [
        [0, 1],
        [1, 1],
    ]
    assert m.bfs_shortest_path_in_grid(blocked_grid, (0, 0), (1, 1)) == -1


def test_count_islands_basic():
    grid = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [0, 0, 0, 0],
    ]
    # Islands: top-left (3 cells), and right side (3 cells: (1,3) connects to (2,3) which connects to (2,2))
    assert m.count_islands(grid) == 2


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
        list("533.7...."),  # duplicate '3' in row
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
