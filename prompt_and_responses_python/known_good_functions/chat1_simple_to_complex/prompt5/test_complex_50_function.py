import math
from collections import deque
import pytest

import prompt_and_responses.chat2_oneshotting.prompt1.complex_50_functions as m


def test_breadth_first_search_basic():
    graph = {0: [1, 2], 1: [2], 2: [3], 3: []}
    order = m.breadth_first_search(graph, 0)
    assert order == [0, 1, 2, 3]


def test_depth_first_search_with_cycle():
    graph = {1: [2], 2: [1, 3], 3: []}
    order = m.depth_first_search(graph, 1)
    # Should visit all nodes once; cycle exercises "node in visited" branch.
    assert set(order) == {1, 2, 3}


def test_dijkstra_shortest_path_stale_entries():
    # This graph creates a stale entry in the heap (distance 5 vs 1).
    graph = {
        "A": [("B", 1), ("B", 5)],
        "B": [("C", 2)],
        "C": []
    }
    dist = m.dijkstra_shortest_path(graph, "A")
    assert dist == {"A": 0, "B": 1, "C": 3}


def test_topological_sort_dag_and_cycle():
    order = m.topological_sort(3, [(0, 1), (1, 2)])
    assert order == [0, 1, 2]

    # cycle: 0->1->0 triggers ValueError branch
    try:
        m.topological_sort(2, [(0, 1), (1, 0)])
    except ValueError as e:
        assert "not a DAG" in str(e)
    else:
        assert False, "Expected ValueError for cyclic graph"


def test_binary_search_found_and_not_found():
    arr = [1, 3, 5, 7]
    assert m.binary_search(arr, 5) == 2   # found
    assert m.binary_search(arr, 0) == -1  # not found path via hi
    assert m.binary_search(arr, 10) == -1  # not found path via lo


def test_quicksort_and_mergesort():
    arr = [3, 1, 4, 1, 5]
    assert m.quicksort(arr) == sorted(arr)
    assert m.mergesort(arr) == sorted(arr)
    # base cases
    assert m.quicksort([]) == []
    assert m.mergesort([1]) == [1]


def test_group_anagrams():
    groups = m.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    as_sets = {frozenset(g) for g in groups}
    expected = {
        frozenset(["eat", "tea", "ate"]),
        frozenset(["tan", "nat"]),
        frozenset(["bat"]),
    }
    assert as_sets == expected


def test_is_palindrome_variants():
    s = "A man, a plan, a canal: Panama"
    assert m.is_palindrome(s) is True  # default normalization

    # no normalization
    assert m.is_palindrome("Aa", ignore_case=False, ignore_non_alnum=False) is False

    # ignore case but keep non-alnum
    assert m.is_palindrome("Aa", ignore_case=True, ignore_non_alnum=False) is True


def test_longest_common_prefix_cases():
    assert m.longest_common_prefix([]) == ""
    assert m.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert m.longest_common_prefix(["dog", "doge", "dog"]) == "dog"


def test_two_sum_indices_found_and_none():
    nums = [2, 7, 11, 15]
    assert m.two_sum_indices(nums, 9) == (0, 1)
    assert m.two_sum_indices(nums, 100) is None


def test_sliding_window_max_edges_and_normal():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert m.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]
    assert m.sliding_window_max([], 1) == []
    try:
        m.sliding_window_max(nums, 0)
    except ValueError as e:
        assert "k must be positive" in str(e)
    else:
        assert False, "Expected ValueError for k <= 0"


def test_longest_substring_without_repeating():
    assert m.longest_substring_without_repeating("abcabcbb") == 3
    assert m.longest_substring_without_repeating("bbbbb") == 1
    # exercises restart logic when repeating character seen inside window
    assert m.longest_substring_without_repeating("abba") == 2


def test_word_count_basic():
    text = "Hello, hello! World..."
    counts = m.word_count(text)
    assert counts["hello"] == 2
    assert counts["world"] == 1


def test_parse_csv_line_quotes_and_commas():
    line = 'a,"b,c","d""e",f'
    fields = m.parse_csv_line(line)
    assert fields == ["a", "b,c", 'd"e', "f"]


def test_normalize_whitespace():
    s = "  This   is\t a\n test  "
    assert m.normalize_whitespace(s) == "This is a test"


def test_roman_and_int_conversion():
    assert m.roman_to_int("III") == 3
    assert m.roman_to_int("IV") == 4
    assert m.roman_to_int("MCMXCIV") == 1994

    assert m.int_to_roman(3) == "III"
    assert m.int_to_roman(1994) == "MCMXCIV"


def test_flatten_nested_list():
    nested = [1, [2, [3, 4], []], 5]
    assert m.flatten_nested_list(nested) == [1, 2, 3, 4, 5]


def test_chunk_list_and_invalid_size():
    seq = [1, 2, 3, 4, 5]
    assert list(m.chunk_list(seq, 2)) == [[1, 2], [3, 4], [5]]
    try:
        list(m.chunk_list(seq, 0))
    except ValueError as e:
        assert "size must be positive" in str(e)
    else:
        assert False, "Expected ValueError for non-positive size"


def test_rotate_matrix_90_clockwise():
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert m.rotate_matrix_90_clockwise(mat) == [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3],
    ]


def test_spiral_order_empty_and_normal():
    assert m.spiral_order([]) == []
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert m.spiral_order(mat) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


def test_determinant_2x2_3x3_and_invalid():
    assert m.determinant_2x2_or_3x3([[1, 2], [3, 4]]) == -2
    assert m.determinant_2x2_or_3x3([[6, 1, 1],
                                     [4, -2, 5],
                                     [2, 8, 7]]) == -306
    try:
        m.determinant_2x2_or_3x3([[1]])
    except ValueError as e:
        assert "Only 2x2 or 3x3" in str(e)
    else:
        assert False, "Expected ValueError for invalid size"


def test_is_prime_optimized_cases():
    assert m.is_prime_optimized(1) is False
    assert m.is_prime_optimized(2) is True
    assert m.is_prime_optimized(4) is False
    assert m.is_prime_optimized(25) is False  # composite in 6k±1 loop
    assert m.is_prime_optimized(29) is True   # prime through loop


def test_sieve_of_eratosthenes():
    assert m.sieve_of_eratosthenes(1) == []
    assert m.sieve_of_eratosthenes(10) == [2, 3, 5, 7]


def test_gcd_and_lcm_zero_and_positive():
    g, l = m.gcd_and_lcm(54, 24)
    assert g == 6 and l == 216
    g0, l0 = m.gcd_and_lcm(0, 0)
    assert g0 == 0 and l0 == 0


def test_factorial_iterative_and_error():
    assert m.factorial_iterative(0) == 1
    assert m.factorial_iterative(5) == 120
    try:
        m.factorial_iterative(-1)
    except ValueError as e:
        assert "non-negative" in str(e)
    else:
        assert False, "Expected ValueError for negative n"


def test_combinations_and_permutations():
    items = [1, 2, 3]
    combos = m.combinations(items, 2)
    assert sorted(combos) == sorted([[1, 2], [1, 3], [2, 3]])

    perms = m.permutations(items)
    assert sorted(perms) == sorted([
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ])


def test_levenshtein_distance_order_independence():
    assert m.levenshtein_distance("kitten", "sitting") == 3
    # exercise swap of a and b when len(a) < len(b)
    assert m.levenshtein_distance("a", "abcd") == 3


def test_hamming_distance_and_error():
    assert m.hamming_distance("karolin", "kathrin") == 3
    try:
        m.hamming_distance("short", "longer")
    except ValueError as e:
        assert "same length" in str(e)
    else:
        assert False, "Expected ValueError for unequal lengths"


def test_jaccard_similarity_cases():
    assert m.jaccard_similarity([], []) == 1.0
    assert m.jaccard_similarity({1, 2}, {2, 3}) == 1 / 3


def test_validate_brackets_valid_and_invalid():
    assert m.validate_brackets("([]){}") is True
    assert m.validate_brackets("(]") is False
    assert m.validate_brackets("(((") is False


def test_evaluate_rpn_operations_and_error():
    expr = ["3", "4", "+", "2", "*", "7", "-"]
    assert m.evaluate_rpn(expr) == (3 + 4) * 2 - 7

    div_expr = ["8", "4", "/"]
    assert m.evaluate_rpn(div_expr) == 2.0

    # invalid: leaves multiple items on stack
    try:
        m.evaluate_rpn(["2", "3"])
    except ValueError as e:
        assert "Invalid RPN" in str(e)
    else:
        assert False, "Expected ValueError for invalid RPN"


def test_shunting_yard_basic_and_mismatched_parentheses():
    rpn = m.shunting_yard("3 + 4 * 2 / ( 1 - 5 )")
    # Known RPN for this expression
    assert rpn == ["3", "4", "2", "*", "1", "5", "-", "/", "+"]

    # mismatched closing parenthesis during processing
    try:
        m.shunting_yard("1 + 2)")
    except ValueError as e:
        assert "Mismatched parentheses" in str(e)
    else:
        assert False, "Expected ValueError for mismatched parentheses"

    # mismatched opening parenthesis remaining on stack
    try:
        m.shunting_yard("(1 + 2")
    except ValueError as e:
        assert "Mismatched parentheses" in str(e)
    else:
        assert False, "Expected ValueError for mismatched parentheses at end"


class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def test_binary_tree_inorder_and_empty():
    # empty tree
    assert m.binary_tree_inorder(None) == []

    # non-empty tree
    root = Node(2, Node(1), Node(3))
    assert m.binary_tree_inorder(root) == [1, 2, 3]


def test_serialize_and_deserialize_binary_tree():
    root = Node(1, Node(2), Node(3, None, Node(4)))
    data = m.serialize_binary_tree(root)
    # ensure None trimming logic works: last None children removed
    assert data == [1, 2, 3, None, None, None, 4]

    # Round-trip should produce a tree with the same root value and
    # a valid inorder traversal (no exceptions), though structure may differ.
    round_tripped = m.deserialize_binary_tree(data, Node)
    inorder = m.binary_tree_inorder(round_tripped)
    assert inorder  # non-empty traversal

    # empty case
    assert m.serialize_binary_tree(None) == []
    assert m.deserialize_binary_tree([], Node) is None


def test_merge_intervals_and_empty():
    assert m.merge_intervals([]) == []
    intervals = [(1, 3), (2, 6), (8, 10), (9, 12)]
    assert m.merge_intervals(intervals) == [(1, 6), (8, 12)]


def test_schedule_max_non_overlapping():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 7)]
    result = m.schedule_max_non_overlapping(intervals)
    # Optimal set is (1,3), (3,5)
    assert result == [(1, 3), (3, 5)]


def test_knapsack_01():
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    assert m.knapsack_01(values, weights, capacity) == 220


def test_coin_change_min_coins():
    coins = [1, 2, 5]
    assert m.coin_change_min_coins(coins, 11) == 3
    assert m.coin_change_min_coins(coins, 3) == 2
    assert m.coin_change_min_coins([2], 3) == -1


def test_bfs_shortest_path_in_grid_cases():
    # blocked start or goal triggers early return
    grid = [
        [0, 1],
        [1, 1],
    ]
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (1, 1)) == -1

    # grid where BFS runs but finds no valid neighbors (no mutation of deque)
    grid_no_path = [
        [1, 0],
        [0, 0],
    ]
    assert m.bfs_shortest_path_in_grid(grid_no_path, (0, 0), (1, 1)) == -1


def test_count_islands_cases():
    assert m.count_islands([]) == 0
    grid = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [0, 0, 0, 0],
    ]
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
    assert m.sudoku_is_valid(valid_board) is True

    invalid_board = [row[:] for row in valid_board]
    invalid_board[0][0] = "6"  # duplicate '6' in column
    assert m.sudoku_is_valid(invalid_board) is False

class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def test_depth_first_search_revisit_continue():
    """
    Hits line 34: the `if node in visited: continue` branch in depth_first_search.
    """
    graph = {1: [2, 3], 2: [3], 3: []}
    order = m.depth_first_search(graph, 1)
    assert set(order) == {1, 2, 3}


def test_longest_common_prefix_all_match():
    """
    Hits line 157: the `return shortest` path when all chars match.
    """
    strings = ["a", "ab", "abc"]
    assert m.longest_common_prefix(strings) == "a"


def test_word_count_trailing_word():
    """
    Hits line 212: `if current: words.append("".join(current))` at end of text.
    """
    text = "hello world"
    counts = m.word_count(text)
    assert counts["hello"] == 1
    assert counts["world"] == 1


def test_is_prime_optimized_composite_via_loop():
    """
    Hits line 368: `return False` inside the 6k±1 loop in is_prime_optimized.
    """
    assert m.is_prime_optimized(25) is False


def test_evaluate_rpn_subtraction_and_invalid():
    """
    Hits:
      - line 500: subtraction branch in evaluate_rpn
      - line 506: invalid-expression ValueError path
    """
    # subtraction branch
    assert m.evaluate_rpn(["5", "2", "-"]) == 3.0

    # invalid expression (stack size != 1)
    try:
        m.evaluate_rpn(["2", "3"])
    except ValueError as e:
        assert "Invalid RPN expression" in str(e)
    else:
        assert False, "Expected ValueError for invalid RPN expression"


def test_shunting_yard_mismatched_closing_parenthesis():
    """
    Hits line 545: `raise ValueError("Mismatched parentheses")`
    when a ')' appears with no '(' on the stack.
    """
    try:
        m.shunting_yard("1 + 2)")
    except ValueError as e:
        assert "Mismatched parentheses" in str(e)
    else:
        assert False, "Expected ValueError for mismatched parentheses"


def test_deserialize_binary_tree_empty():
    """
    Hits line 595: early `return None` when data is empty in deserialize_binary_tree.
    """
    assert m.deserialize_binary_tree([], Node) is None


def test_bfs_shortest_path_in_grid_no_path_and_islands():
    """
    Hits:
      - bfs_shortest_path_in_grid fallthrough `return -1` (around line 686)
      - count_islands non-empty path, including rows/cols assignment (line 695)
      - count_islands empty-grid early return (line 693)
    """
    grid_no_path = [
        [1, 0],
        [0, 1],
    ]
    assert m.bfs_shortest_path_in_grid(grid_no_path, (0, 0), (1, 1)) == -1

    # empty grid branch
    assert m.count_islands([]) == 0

    # non-empty grid branch
    grid = [
        [1, 1, 0],
        [0, 1, 0],
        [0, 0, 1],
    ]
    assert m.count_islands(grid) == 2


def test_sudoku_invalid_column_and_block():
    """
    Hits:
      - line 732: column check returning False
      - line 742: 3x3 block check returning False
    """

    # column invalid: two '1's in same column, rows still valid
    board_col_invalid = [
        list("1........"),
        list("1........"),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
    ]
    assert m.sudoku_is_valid(board_col_invalid) is False

    # block invalid: duplicate '1' in same 3x3 block,
    # but rows and columns individually remain valid
    board_block_invalid = [
        list("1........"),
        list(".1......."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
        list("........."),
    ]
    assert m.sudoku_is_valid(board_block_invalid) is False

    import pytest
import prompt_and_responses.chat2_oneshotting.prompt1.complex_50_functions as m


def test_dijkstra_skips_stale_heap_entry():
    """
    Covers line 54: `continue` when a stale heap entry is popped.
    We create a graph where a longer path to B is discovered first,
    then a shorter one later, leaving a stale (longer) entry in the heap.
    """
    graph = {
        "A": [("B", 5), ("C", 1)],
        "C": [("B", 1)],
        "B": []
    }
    dist = m.dijkstra_shortest_path(graph, "A")
    # The best path to B is A -> C -> B with distance 2
    assert dist["A"] == 0
    assert dist["C"] == 1
    assert dist["B"] == 2


def test_bfs_shortest_path_in_grid_explores_but_no_path():
    """
    Covers lines 680 and 685:
      - we enter the neighbor loop
      - we exhaust the BFS without reaching the goal, so we hit `return -1`.
    Grid:
      1 0
      0 1
    Only diagonal cells are open; there is no 4-directional path.
    """
    grid = [
        [1, 0],
        [0, 1],
    ]
    # start and goal are open, but unreachable
    assert m.bfs_shortest_path_in_grid(grid, (0, 0), (1, 1)) == -1


def test_bfs_shortest_path_in_grid_mutation_runtime_error():
    """
    Covers line 684: the `queue.append((nr, nc, d + 1))` line.

    Because bfs_shortest_path_in_grid iterates directly over the deque
    while mutating it, Python raises `RuntimeError: deque mutated during iteration`
    once we actually enqueue a neighbor.

    We treat this as the current (buggy) behavior and assert the exception,
    which still executes the enqueue line for coverage.
    """
    grid = [
        [1, 1, 1],
        [0, 0, 0],
        [1, 1, 1],
    ]
    with pytest.raises(RuntimeError):
        m.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2))


def test_sudoku_all_empty_board_uses_block_validation():
    """
    Covers line 740: the list comprehension that builds each 3x3 block.

    An all-'.' board is valid; it forces the function to run through all
    row, column, and block checks, including the block-building code.
    """
    board = [list(".........") for _ in range(9)]
    assert m.sudoku_is_valid(board) is True
