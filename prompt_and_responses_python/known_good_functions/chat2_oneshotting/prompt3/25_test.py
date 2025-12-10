"""
Tests for the first 25 functions in complex_50_functions.py

These tests are written for pytest and are designed to give 100%
statement coverage (for executable lines) for functions 1–25.
"""

from collections import Counter
import complex_50_functions as c50
import pytest


# ---------------------------------------------------------------------------
# Function 1: breadth_first_search
# ---------------------------------------------------------------------------

def test_breadth_first_search_basic():
    graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
    assert c50.breadth_first_search(graph, 1) == [1, 2, 3, 4]


def test_breadth_first_search_single_node():
    graph = {1: []}
    assert c50.breadth_first_search(graph, 1) == [1]


# ---------------------------------------------------------------------------
# Function 2: depth_first_search
# ---------------------------------------------------------------------------

def test_depth_first_search_basic():
    graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
    # Because neighbors are traversed in reversed order, we know this order:
    assert c50.depth_first_search(graph, 1) == [1, 2, 4, 3]


def test_depth_first_search_triggers_continue_branch():
    # Construct a graph that pushes the same node twice onto the stack
    # so that the "if node in visited: continue" branch executes.
    graph = {1: [2, 2], 2: []}
    assert c50.depth_first_search(graph, 1) == [1, 2]


def test_depth_first_search_single_node():
    assert c50.depth_first_search({1: []}, 1) == [1]


# ---------------------------------------------------------------------------
# Function 3: dijkstra_shortest_path
# ---------------------------------------------------------------------------

def test_dijkstra_shortest_path_basic():
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    dist = c50.dijkstra_shortest_path(graph, "A")
    assert dist["A"] == 0
    assert dist["C"] == 3
    assert dist["D"] == 4


def test_dijkstra_shortest_path_unreachable_nodes():
    graph = {"A": [("B", 2)], "B": [], "C": []}
    dist = c50.dijkstra_shortest_path(graph, "A")
    # "C" is unreachable and therefore absent
    assert dist == {"A": 0, "B": 2}


# ---------------------------------------------------------------------------
# Function 4: topological_sort
# ---------------------------------------------------------------------------

def test_topological_sort_valid_dag():
    order = c50.topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)])
    # Both of these are valid topological orders for the given edges
    assert order in ([0, 1, 2, 3], [0, 2, 1, 3])


def test_topological_sort_cycle_raises():
    with pytest.raises(ValueError):
        c50.topological_sort(3, [(0, 1), (1, 2), (2, 0)])


# ---------------------------------------------------------------------------
# Function 5: binary_search
# ---------------------------------------------------------------------------

def test_binary_search_found_left_right_middle():
    arr = [1, 3, 5, 7, 9]
    assert c50.binary_search(arr, 1) == 0
    assert c50.binary_search(arr, 9) == 4
    assert c50.binary_search(arr, 5) == 2


def test_binary_search_not_found_and_empty():
    arr = [1, 3, 5, 7, 9]
    assert c50.binary_search(arr, 4) == -1
    assert c50.binary_search([], 1) == -1


# ---------------------------------------------------------------------------
# Function 6: quicksort
# ---------------------------------------------------------------------------

def test_quicksort_unsorted():
    arr = [3, 1, 4, 1, 5, 9, 2]
    assert c50.quicksort(arr) == sorted(arr)


def test_quicksort_sorted_and_duplicates():
    arr = [1, 1, 1, 2, 2, 3]
    assert c50.quicksort(arr) == arr


# ---------------------------------------------------------------------------
# Function 7: mergesort
# ---------------------------------------------------------------------------

def test_mergesort_unsorted():
    arr = [5, 2, 4, 6, 1, 3]
    assert c50.mergesort(arr) == sorted(arr)


def test_mergesort_empty():
    assert c50.mergesort([]) == []


# ---------------------------------------------------------------------------
# Function 8: group_anagrams
# ---------------------------------------------------------------------------

def test_group_anagrams_basic_and_empty():
    groups = c50.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    sorted_groups = sorted(sorted(g) for g in groups)
    expected = sorted([["ate", "eat", "tea"], ["nat", "tan"], ["bat"]])
    assert sorted_groups == expected
    assert c50.group_anagrams([]) == []


# ---------------------------------------------------------------------------
# Function 9: is_palindrome
# ---------------------------------------------------------------------------

def test_is_palindrome_with_normalization():
    assert c50.is_palindrome("A man, a plan, a canal: Panama")
    assert not c50.is_palindrome("hello")


def test_is_palindrome_without_normalization_flags():
    # Case-sensitive and punctuation-sensitive
    assert not c50.is_palindrome("Aa", ignore_case=False, ignore_non_alnum=False)
    # Case-insensitive but still punctuation-sensitive
    assert c50.is_palindrome("Aa", ignore_case=True, ignore_non_alnum=False)


# ---------------------------------------------------------------------------
# Function 10: longest_common_prefix
# ---------------------------------------------------------------------------

def test_longest_common_prefix_normal_cases():
    assert c50.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert c50.longest_common_prefix(["dog", "racecar", "car"]) == ""


def test_longest_common_prefix_edge_cases():
    assert c50.longest_common_prefix([]) == ""
    assert c50.longest_common_prefix(["single"]) == "single"


# ---------------------------------------------------------------------------
# Function 11: two_sum_indices
# ---------------------------------------------------------------------------

def test_two_sum_indices_found_and_none():
    nums = [2, 7, 11, 15]
    assert c50.two_sum_indices(nums, 9) == (0, 1)

    nums2 = [3, 2, 4]
    res = c50.two_sum_indices(nums2, 6)
    assert res in ((0, 2), (1, 2))  # depending on internal ordering

    assert c50.two_sum_indices([1, 2, 3], 7) is None


# ---------------------------------------------------------------------------
# Function 12: sliding_window_max
# ---------------------------------------------------------------------------

def test_sliding_window_max_normal():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert c50.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]


def test_sliding_window_max_small_and_empty():
    assert c50.sliding_window_max([1], 1) == [1]
    assert c50.sliding_window_max([], 1) == []
    # window larger than array
    assert c50.sliding_window_max([1, 2], 3) == []


def test_sliding_window_max_invalid_k_raises():
    for bad_k in (0, -1):
        with pytest.raises(ValueError):
            c50.sliding_window_max([1, 2, 3], bad_k)


# ---------------------------------------------------------------------------
# Function 13: longest_substring_without_repeating
# ---------------------------------------------------------------------------

def test_longest_substring_without_repeating():
    assert c50.longest_substring_without_repeating("abcabcbb") == 3
    assert c50.longest_substring_without_repeating("bbbbb") == 1
    assert c50.longest_substring_without_repeating("") == 0


# ---------------------------------------------------------------------------
# Function 14: word_count
# ---------------------------------------------------------------------------

def test_word_count_basic_and_blank():
    counts = c50.word_count("Hello, hello!! World")
    assert counts == Counter({"hello": 2, "world": 1})
    assert c50.word_count("   ") == Counter()


# ---------------------------------------------------------------------------
# Function 15: parse_csv_line
# ---------------------------------------------------------------------------

def test_parse_csv_line_simple_and_empty():
    assert c50.parse_csv_line("a,b,c") == ["a", "b", "c"]
    assert c50.parse_csv_line("") == [""]


def test_parse_csv_line_with_quotes_and_commas():
    line = '"a","b, b","c""c"'
    assert c50.parse_csv_line(line) == ["a", "b, b", 'c"c']


# ---------------------------------------------------------------------------
# Function 16: normalize_whitespace
# ---------------------------------------------------------------------------

def test_normalize_whitespace_basic_and_empty():
    assert c50.normalize_whitespace("  this  is\n a\ttest ") == "this is a test"
    assert c50.normalize_whitespace("") == ""


# ---------------------------------------------------------------------------
# Function 17: roman_to_int
# ---------------------------------------------------------------------------

def test_roman_to_int_basic_values():
    assert c50.roman_to_int("III") == 3
    assert c50.roman_to_int("IV") == 4
    assert c50.roman_to_int("MCMXCIV") == 1994
    assert c50.roman_to_int("LVIII") == 58


# ---------------------------------------------------------------------------
# Function 18: int_to_roman
# ---------------------------------------------------------------------------

def test_int_to_roman_basic_values():
    assert c50.int_to_roman(3) == "III"
    assert c50.int_to_roman(4) == "IV"
    assert c50.int_to_roman(9) == "IX"
    assert c50.int_to_roman(58) == "LVIII"
    assert c50.int_to_roman(1994) == "MCMXCIV"


# ---------------------------------------------------------------------------
# Function 19: flatten_nested_list
# ---------------------------------------------------------------------------

def test_flatten_nested_list_various():
    assert c50.flatten_nested_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
    assert c50.flatten_nested_list([]) == []
    assert c50.flatten_nested_list([[[[1]]]]) == [1]


# ---------------------------------------------------------------------------
# Function 20: chunk_list
# ---------------------------------------------------------------------------

def test_chunk_list_basic_and_empty():
    assert list(c50.chunk_list([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(c50.chunk_list([], 3)) == []


def test_chunk_list_invalid_size_raises():
    with pytest.raises(ValueError):
        list(c50.chunk_list([1, 2, 3], 0))


# ---------------------------------------------------------------------------
# Function 21: rotate_matrix_90_clockwise
# ---------------------------------------------------------------------------

def test_rotate_matrix_90_clockwise_basic_and_1x1():
    matrix = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]]
    rotated = c50.rotate_matrix_90_clockwise([row[:] for row in matrix])
    assert rotated == [[7, 4, 1],
                       [8, 5, 2],
                       [9, 6, 3]]

    assert c50.rotate_matrix_90_clockwise([[1]]) == [[1]]


# ---------------------------------------------------------------------------
# Function 22: spiral_order
# ---------------------------------------------------------------------------

def test_spiral_order_square_and_rectangular_and_empty():
    m1 = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
    assert c50.spiral_order(m1) == [1, 2, 3, 6, 9, 8, 7, 4, 5]

    m2 = [[1, 2, 3, 4],
          [5, 6, 7, 8],
          [9, 10, 11, 12]]
    assert c50.spiral_order(m2) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

    assert c50.spiral_order([]) == []


# ---------------------------------------------------------------------------
# Function 23: determinant_2x2_or_3x3
# ---------------------------------------------------------------------------

def test_determinant_2x2_or_3x3_valid_matrices():
    assert c50.determinant_2x2_or_3x3([[1, 2], [3, 4]]) == -2
    assert c50.determinant_2x2_or_3x3([[6, 1, 1],
                                       [4, -2, 5],
                                       [2, 8, 7]]) == -306


def test_determinant_2x2_or_3x3_invalid_size_raises():
    with pytest.raises(ValueError):
        c50.determinant_2x2_or_3x3([[1]])


# ---------------------------------------------------------------------------
# Function 24: is_prime_optimized
# ---------------------------------------------------------------------------

def test_is_prime_optimized_various():
    assert not c50.is_prime_optimized(1)
    assert c50.is_prime_optimized(2)
    assert c50.is_prime_optimized(3)
    assert not c50.is_prime_optimized(4)
    assert c50.is_prime_optimized(29)
    assert not c50.is_prime_optimized(100)
    # Hit the 6k±1 loop branch where a divisor is found inside the loop
    assert not c50.is_prime_optimized(25)


# ---------------------------------------------------------------------------
# Function 25: sieve_of_eratosthenes
# ---------------------------------------------------------------------------

def test_sieve_of_eratosthenes_small_limits():
    assert c50.sieve_of_eratosthenes(1) == []
    assert c50.sieve_of_eratosthenes(2) == [2]
    assert c50.sieve_of_eratosthenes(10) == [2, 3, 5, 7]
##PROMPT 4:
"""
Tests for functions 26–45 in complex_50_functions.py

These tests are written for pytest and aim for 100% statement coverage
of functions 26 through 45.
"""

import math
import complex_50_functions as c50
import pytest


# ---------------------------------------------------------------------------
# Function 26: gcd_and_lcm
# ---------------------------------------------------------------------------

def test_gcd_and_lcm_normal_and_with_zero():
    g, l = c50.gcd_and_lcm(12, 18)
    assert g == 6
    assert l == 36

    # Both a and b zero -> gcd is 0, lcm branch g == 0
    g0, l0 = c50.gcd_and_lcm(0, 0)
    assert g0 == 0
    assert l0 == 0


# ---------------------------------------------------------------------------
# Function 27: factorial_iterative
# ---------------------------------------------------------------------------

def test_factorial_iterative_basic_values():
    assert c50.factorial_iterative(0) == 1
    assert c50.factorial_iterative(1) == 1
    assert c50.factorial_iterative(5) == 120


def test_factorial_iterative_negative_raises():
    with pytest.raises(ValueError):
        c50.factorial_iterative(-1)


# ---------------------------------------------------------------------------
# Function 28: combinations
# ---------------------------------------------------------------------------

def test_combinations_basic_and_zero_k():
    items = [1, 2, 3]
    combs = c50.combinations(items, 2)
    assert sorted(combs) == sorted([[1, 2], [1, 3], [2, 3]])

    # k == 0: should get one empty combination
    assert c50.combinations(items, 0) == [[]]


# ---------------------------------------------------------------------------
# Function 29: permutations
# ---------------------------------------------------------------------------

def test_permutations_nonempty_and_empty():
    items = [1, 2, 3]
    perms = c50.permutations(items)
    assert sorted(perms) == sorted([
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ])

    # Empty list: single empty permutation
    assert c50.permutations([]) == [[]]


# ---------------------------------------------------------------------------
# Function 30: levenshtein_distance
# ---------------------------------------------------------------------------

def test_levenshtein_distance_equal_and_swapped():
    # Equal strings -> 0 distance, also tests no swap branch
    assert c50.levenshtein_distance("abc", "abc") == 0

    # len(a) < len(b) branch triggers swap
    assert c50.levenshtein_distance("kitten", "sitting") == 3


# ---------------------------------------------------------------------------
# Function 31: hamming_distance
# ---------------------------------------------------------------------------

def test_hamming_distance_normal_and_raises():
    assert c50.hamming_distance("karolin", "kathrin") == 3

    with pytest.raises(ValueError):
        c50.hamming_distance("short", "longer")


# ---------------------------------------------------------------------------
# Function 32: jaccard_similarity
# ---------------------------------------------------------------------------

def test_jaccard_similarity_basic_and_both_empty():
    # Normal non-empty sets
    sim = c50.jaccard_similarity({1, 2, 3}, {2, 3, 4})
    assert sim == 2 / 4

    # Both empty -> special branch returns 1.0
    assert c50.jaccard_similarity([], []) == 1.0


# ---------------------------------------------------------------------------
# Function 33: validate_brackets
# ---------------------------------------------------------------------------

def test_validate_brackets_valid_cases():
    assert c50.validate_brackets("()")
    assert c50.validate_brackets("([]{})")
    # Non-bracket characters are ignored
    assert c50.validate_brackets("a + (b * c) - [d/e]")


def test_validate_brackets_invalid_closing_and_unclosed():
    # Invalid closing: stack mismatch path
    assert not c50.validate_brackets("(]")
    # Closing with empty stack path
    assert not c50.validate_brackets(")()")
    # Unclosed opening bracket: final 'not stack' is False
    assert not c50.validate_brackets("(")


# ---------------------------------------------------------------------------
# Function 34: evaluate_rpn
# ---------------------------------------------------------------------------

def test_evaluate_rpn_simple_operations_all_ops():
    # Covers +, -, *, /
    assert c50.evaluate_rpn(["3", "4", "+"]) == 7.0
    assert c50.evaluate_rpn(["10", "3", "-"]) == 7.0
    assert c50.evaluate_rpn(["2", "5", "*"]) == 10.0
    assert c50.evaluate_rpn(["8", "2", "/"]) == 4.0


def test_evaluate_rpn_complex_expression():
    # 5 1 2 + 4 * + 3 -  = 5 + ((1 + 2) * 4) - 3 = 14
    tokens = ["5", "1", "2", "+", "4", "*", "+", "3", "-"]
    assert c50.evaluate_rpn(tokens) == 14.0


def test_evaluate_rpn_invalid_expression_len_stack_not_one():
    # Leaves two values on stack, triggers final ValueError
    with pytest.raises(ValueError):
        c50.evaluate_rpn(["1", "2", "3", "+"])


# ---------------------------------------------------------------------------
# Function 35: shunting_yard
# ---------------------------------------------------------------------------

def test_shunting_yard_basic_precedence():
    # 3 + 4 * 2  -> 3 4 2 * +
    rpn = c50.shunting_yard("3 + 4 * 2")
    assert rpn == ["3", "4", "2", "*", "+"]


def test_shunting_yard_parentheses_and_precedence():
    # 3 * (4 + 2) -> 3 4 2 + *
    rpn = c50.shunting_yard("3 * (4 + 2)")
    assert rpn == ["3", "4", "2", "+", "*"]


def test_shunting_yard_mismatched_parentheses_closing():
    # Extra closing parenthesis: error in ')' branch
    with pytest.raises(ValueError):
        c50.shunting_yard("3 + 4)")


def test_shunting_yard_mismatched_parentheses_opening_leftover():
    # Missing closing parenthesis: '(' left on stack at end
    with pytest.raises(ValueError):
        c50.shunting_yard("(3 + 4")


# ---------------------------------------------------------------------------
# Helper: simple Binary Tree Node for tree-related functions
# ---------------------------------------------------------------------------

class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# Function 36: binary_tree_inorder
# ---------------------------------------------------------------------------

def test_binary_tree_inorder_non_empty_and_empty():
    # Build tree:    2
    #               / \
    #              1   3
    root = Node(2, Node(1), Node(3))
    assert c50.binary_tree_inorder(root) == [1, 2, 3]

    # Empty tree
    assert c50.binary_tree_inorder(None) == []


# ---------------------------------------------------------------------------
# Function 37: serialize_binary_tree
# ---------------------------------------------------------------------------

def test_serialize_binary_tree_full_and_none():
    # Tree:      1
    #           / \
    #          2   3
    #               \
    #                4
    root = Node(1, Node(2), Node(3, None, Node(4)))
    ser = c50.serialize_binary_tree(root)
    # Level-order with None placeholders, trimmed at end
    assert ser == [1, 2, 3, None, None, None, 4]

    # None root
    assert c50.serialize_binary_tree(None) == []


# ---------------------------------------------------------------------------
# Function 38: deserialize_binary_tree
# ---------------------------------------------------------------------------

def test_deserialize_binary_tree_basic_and_empty():
    data = [1, 2, 3, None, None, None, 4]
    root = c50.deserialize_binary_tree(data, Node)
    # Re-serialize to confirm structure and exercise both left/right/None branches
    assert c50.serialize_binary_tree(root) == data

    # Empty data -> None root
    assert c50.deserialize_binary_tree([], Node) is None


# ---------------------------------------------------------------------------
# Function 39: merge_intervals
# ---------------------------------------------------------------------------

def test_merge_intervals_overlapping_and_disjoint():
    intervals = [(1, 3), (2, 6), (8, 10), (15, 18)]
    merged = c50.merge_intervals(intervals)
    assert merged == [(1, 6), (8, 10), (15, 18)]

    # Non-overlapping remain separate
    intervals2 = [(1, 2), (3, 4)]
    merged2 = c50.merge_intervals(intervals2)
    assert merged2 == [(1, 2), (3, 4)]


def test_merge_intervals_empty():
    assert c50.merge_intervals([]) == []


# ---------------------------------------------------------------------------
# Function 40: schedule_max_non_overlapping
# ---------------------------------------------------------------------------

def test_schedule_max_non_overlapping_basic():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 7), (5, 9)]
    # Optimal set: (1,3), (3,5), (5,9)
    result = c50.schedule_max_non_overlapping(intervals)
    assert result == [(1, 3), (3, 5), (5, 9)]

    # All disjoint -> all selected
    intervals2 = [(0, 1), (1, 2), (2, 3)]
    result2 = c50.schedule_max_non_overlapping(intervals2)
    assert result2 == intervals2


# ---------------------------------------------------------------------------
# Function 41: knapsack_01
# ---------------------------------------------------------------------------

def test_knapsack_01_basic():
    # Values and weights, capacity 7:
    # best is item with value 10 (weight 5) and skip heavy item
    values = [10, 20]
    weights = [5, 10]
    capacity = 7
    assert c50.knapsack_01(values, weights, capacity) == 10

    # Another case where we can take both
    values2 = [10, 40, 30, 50]
    weights2 = [5, 4, 6, 3]
    capacity2 = 10
    # Known optimal value is 90 (items with values 40 and 50)
    assert c50.knapsack_01(values2, weights2, capacity2) == 90


# ---------------------------------------------------------------------------
# Function 42: coin_change_min_coins
# ---------------------------------------------------------------------------

def test_coin_change_min_coins_possible_and_impossible():
    coins = [1, 2, 5]
    amount = 11
    # 11 = 5 + 5 + 1 -> 3 coins
    assert c50.coin_change_min_coins(coins, amount) == 3

    # Impossible case -> -1 branch
    assert c50.coin_change_min_coins([2], 3) == -1


# ---------------------------------------------------------------------------
# Function 43: bfs_shortest_path_in_grid
# ---------------------------------------------------------------------------

def test_bfs_shortest_path_in_grid_basic_path_and_blocked():
    grid = [
        [1, 1, 1],
        [0, 1, 0],
        [1, 1, 1],
    ]
    # Shortest path from top-left to bottom-right is length 4
    assert c50.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2)) == 4

    # Start or goal blocked -> immediate -1
    grid_blocked = [
        [0, 1],
        [1, 1],
    ]
    
    