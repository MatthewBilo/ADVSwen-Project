import math
from collections import Counter

import pytest

import complex_50_functions as c


class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Graph algorithms ---


def test_breadth_first_search_basic():
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": [],
        "D": [],
    }
    # Expected BFS order from A
    assert c.breadth_first_search(graph, "A") == ["A", "B", "C", "D"]


def test_depth_first_search_basic():
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": [],
        "D": [],
    }
    # DFS order given implementation that pushes neighbors in reversed order
    assert c.depth_first_search(graph, "A") == ["A", "B", "D", "C"]


def test_dijkstra_shortest_path():
    graph = {
        "A": [("B", 2), ("C", 5)],
        "B": [("C", 1)],
        "C": [],
    }
    dist = c.dijkstra_shortest_path(graph, "A")
    assert dist == {"A": 0, "B": 2, "C": 3}


def test_topological_sort_and_cycle_detection():
    num_nodes = 4
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    order = c.topological_sort(num_nodes, edges)
    pos = {node: i for i, node in enumerate(order)}
    # Check that every edge goes forward
    for u, v in edges:
        assert pos[u] < pos[v]

    # Cyclic graph should raise
    with pytest.raises(ValueError):
        c.topological_sort(3, [(0, 1), (1, 2), (2, 0)])


# --- Searching / sorting ---


def test_binary_search_found_and_not_found():
    arr = [1, 3, 5, 7, 9]
    assert c.binary_search(arr, 1) == 0
    assert c.binary_search(arr, 9) == 4
    assert c.binary_search(arr, 6) == -1


def test_quicksort_and_mergesort():
    arr = [3, 1, 4, 1, 5, 9, 2]
    expected = sorted(arr)
    assert c.quicksort(arr) == expected
    assert c.mergesort(arr) == expected
    assert c.quicksort([]) == []
    assert c.mergesort([]) == []


# --- String / collection utilities ---


def test_group_anagrams():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = c.group_anagrams(words)
    canonical = {tuple(sorted(g)) for g in groups}
    assert canonical == {
        ("ate", "eat", "tea"),
        ("nat", "tan"),
        ("bat",),
    }


def test_is_palindrome_variants():
    assert c.is_palindrome("Racecar")
    assert c.is_palindrome("A man, a plan, a canal: Panama")
    assert not c.is_palindrome("hello")
    # With flags disabled
    assert not c.is_palindrome("Aa", ignore_case=False, ignore_non_alnum=False)


def test_longest_common_prefix_and_empty():
    assert c.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert c.longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert c.longest_common_prefix([]) == ""
    assert c.longest_common_prefix(["alone"]) == "alone"


def test_two_sum_indices():
    nums = [2, 7, 11, 15]
    target = 9
    # Should return indices (0, 1) in some order
    i, j = c.two_sum_indices(nums, target)
    assert nums[i] + nums[j] == target
    assert {i, j} == {0, 1}


def test_sliding_window_max_cases():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert c.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]
    assert c.sliding_window_max([], 3) == []
    with pytest.raises(ValueError):
        c.sliding_window_max(nums, 0)


def test_longest_substring_without_repeating():
    assert c.longest_substring_without_repeating("abcabcbb") == 3
    assert c.longest_substring_without_repeating("bbbbb") == 1
    assert c.longest_substring_without_repeating("") == 0


def test_word_count_basic():
    text = "Hello, hello world! World?"
    counts = c.word_count(text)
    assert counts == Counter({"hello": 2, "world": 2})


def test_parse_csv_line_quotes_and_escapes():
    line = 'a,"b,c","d""e",f'
    fields = c.parse_csv_line(line)
    assert fields == ["a", "b,c", 'd"e', "f"]


def test_normalize_whitespace():
    s = "  this\tis\n  a   test  "
    assert c.normalize_whitespace(s) == "this is a test"


# --- List / numeric utilities ---


def test_flatten_nested_list():
    nested = [1, [2, [3, 4], 5], [], [6]]
    assert c.flatten_nested_list(nested) == [1, 2, 3, 4, 5, 6]


def test_chunk_list_valid_and_invalid():
    seq = [1, 2, 3, 4, 5]
    assert list(c.chunk_list(seq, 2)) == [[1, 2], [3, 4], [5]]
    with pytest.raises(ValueError):
        list(c.chunk_list(seq, 0))


def test_gcd_and_lcm():
    g, l = c.gcd_and_lcm(12, 18)
    assert g == 6 and l == 36
    g0, l0 = c.gcd_and_lcm(0, 5)
    assert g0 == 5 and l0 == 0


def test_combinations_and_permutations():
    items = [1, 2, 3]
    combs = c.combinations(items, 2)
    assert sorted(combs) == [[1, 2], [1, 3], [2, 3]]
    perms = c.permutations(items)
    assert len(perms) == math.factorial(len(items))
    assert [1, 2, 3] in perms
    assert [3, 2, 1] in perms


def test_factorial_iterative_and_error():
    assert c.factorial_iterative(0) == 1
    assert c.factorial_iterative(5) == 120
    with pytest.raises(ValueError):
        c.factorial_iterative(-1)


def test_determinant_2x2_3x3_and_invalid():
    mat2 = [[1, 2], [3, 4]]
    assert c.determinant_2x2_or_3x3(mat2) == -2
    mat3 = [[1, 2, 3], [0, 1, 4], [5, 6, 0]]
    assert c.determinant_2x2_or_3x3(mat3) == 1
    with pytest.raises(ValueError):
        c.determinant_2x2_or_3x3([[1]])


def test_is_prime_optimized_and_sieve():
    primes_under_20 = c.sieve_of_eratosthenes(20)
    assert primes_under_20 == [2, 3, 5, 7, 11, 13, 17, 19]
    for p in primes_under_20:
        assert c.is_prime_optimized(p)
    for n in range(0, 21):
        if n not in primes_under_20:
            assert not c.is_prime_optimized(n)
    assert c.sieve_of_eratosthenes(1) == []


def test_int_to_roman_and_roman_to_int_roundtrip():
    for num in [1, 4, 9, 58, 1994]:
        roman = c.int_to_roman(num)
        assert c.roman_to_int(roman) == num


def test_rotate_matrix_90_clockwise():
    mat = [
        [1, 2],
        [3, 4],
    ]
    assert c.rotate_matrix_90_clockwise(mat) == [
        [3, 1],
        [4, 2],
    ]


def test_spiral_order_and_empty():
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert c.spiral_order(mat) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert c.spiral_order([]) == []


# --- Grid and graph utilities ---


def test_bfs_shortest_path_in_grid():
    grid = [
        [1, 1, 0],
        [0, 1, 1],
        [0, 0, 1],
    ]
    assert c.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2)) == 4
    # Blocked start or goal
    assert c.bfs_shortest_path_in_grid(grid, (0, 2), (2, 2)) == -1


def test_count_islands():
    grid = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [0, 0, 0, 0],
    ]
    assert c.count_islands(grid) == 3
    assert c.count_islands([]) == 0


# --- Distances and similarities ---


def test_levenshtein_distance():
    assert c.levenshtein_distance("kitten", "sitting") == 3
    assert c.levenshtein_distance("", "") == 0
    assert c.levenshtein_distance("a", "") == 1
    assert c.levenshtein_distance("abc", "abc") == 0


def test_hamming_distance_and_error():
    assert c.hamming_distance("karolin", "kathrin") == 3
    with pytest.raises(ValueError):
        c.hamming_distance("short", "longer")


def test_jaccard_similarity_cases():
    assert c.jaccard_similarity({1, 2, 3}, {2, 3, 4}) == pytest.approx(2 / 4)
    assert c.jaccard_similarity(set(), set()) == 1.0
    assert c.jaccard_similarity({1}, {2}) == 0.0


# --- Brackets and expression parsing ---


def test_validate_brackets():
    assert c.validate_brackets("()[]{}")
    assert c.validate_brackets("{[()()]}")
    assert not c.validate_brackets("(]")
    assert not c.validate_brackets("(((")


def test_evaluate_rpn_valid_and_invalid():
    assert c.evaluate_rpn(["2", "3", "+"]) == pytest.approx(5.0)
    assert c.evaluate_rpn(["4", "13", "5", "/", "+"]) == pytest.approx(6.6, rel=1e-1)
    with pytest.raises(ValueError):
        c.evaluate_rpn(["2", "3", "+", "4"])


def test_shunting_yard_valid_and_mismatched_parentheses():
    expr = "3 + 4 * 2 / (1 - 5)"
    rpn = c.shunting_yard(expr)
    # Evaluate via our RPN evaluator and compare with Python eval
    value = c.evaluate_rpn(rpn)
    assert value == pytest.approx(eval(expr))
    with pytest.raises(ValueError):
        c.shunting_yard("(1 + 2")


# --- Binary tree helpers ---


def _build_sample_tree():
    #      1
    #     / \
    #    2   3
    #   / \
    #  4   5
    n4 = Node(4)
    n5 = Node(5)
    n2 = Node(2, n4, n5)
    n3 = Node(3)
    n1 = Node(1, n2, n3)
    return n1


def test_binary_tree_serialization_roundtrip_and_inorder():
    root = _build_sample_tree()
    serialized = c.serialize_binary_tree(root)
    # There should be some Nones trimmed from the right
    assert serialized[0] == 1
    deserialized = c.deserialize_binary_tree(serialized, Node)
    assert c.serialize_binary_tree(deserialized) == serialized

    # Inorder traversal should be [4, 2, 5, 1, 3]
    assert c.binary_tree_inorder(deserialized) == [4, 2, 5, 1, 3]


# --- Interval and DP style algorithms ---


def test_merge_intervals_and_empty():
    intervals = [(1, 3), (2, 6), (8, 10), (15, 18)]
    assert c.merge_intervals(intervals) == [(1, 6), (8, 10), (15, 18)]
    assert c.merge_intervals([]) == []


def test_schedule_max_non_overlapping():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 6)]
    selected = c.schedule_max_non_overlapping(intervals)
    # Should not overlap
    for (s1, e1), (s2, e2) in zip(selected, selected[1:]):
        assert e1 <= s2


def test_knapsack_01():
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    # Standard example: optimal value 220
    assert c.knapsack_01(values, weights, capacity) == 220


def test_coin_change_min_coins():
    coins = [1, 2, 5]
    assert c.coin_change_min_coins(coins, 11) == 3  # 5 + 5 + 1
    assert c.coin_change_min_coins(coins, 3) == 2   # 1 + 2
    assert c.coin_change_min_coins(coins, 0) == 0
    assert c.coin_change_min_coins([2], 3) == -1


# --- Sudoku ---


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
    invalid_board = [row[:] for row in valid_board]
    invalid_board[0][1] = "5"  # Duplicate 5 in first row

    assert c.sudoku_is_valid(valid_board)
    assert not c.sudoku_is_valid(invalid_board)
