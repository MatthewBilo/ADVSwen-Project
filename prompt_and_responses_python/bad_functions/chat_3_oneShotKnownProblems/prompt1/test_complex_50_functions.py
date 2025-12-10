import math
import pytest

import complex_50_functions as mod

# Function 1: breadth_first_search
def test_fn01_breadth_first_search_simple():
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': [],
        'D': []
    }
    order = mod.breadth_first_search(graph, 'A')
    # BFS order should be A, B, C, D
    assert list(order) == ['A', 'B', 'C', 'D']


# Function 2: depth_first_search
def test_fn02_depth_first_search_simple():
    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': [],
        'D': []
    }
    order = mod.depth_first_search(graph, 'A')
    # Using stack with reversed neighbors, one valid DFS order is A, B, D, C
    assert order == ['A', 'B', 'D', 'C']


# Function 3: dijkstra_shortest_path
def test_fn03_dijkstra_shortest_path_simple():
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5)],
        'C': [('D', 1)],
        'D': []
    }
    dist = mod.dijkstra_shortest_path(graph, 'A')
    assert dist['A'] == 0
    assert dist['B'] == 1
    assert dist['C'] == 3  # via B
    assert dist['D'] == 4  # A->B->C->D


# Function 4: topological_sort
def test_fn04_topological_sort_dag_and_cycle():
    order = mod.topological_sort(4, [(0, 1), (1, 2), (2, 3)])
    assert order == [0, 1, 2, 3]

    # graph with a cycle should raise
    with pytest.raises(ValueError):
        mod.topological_sort(3, [(0, 1), (1, 2), (2, 0)])


# Function 5: binary_search
def test_fn05_binary_search_found_and_not_found():
    arr = [1, 3, 5, 7, 9]
    assert mod.binary_search(arr, 1) == 0
    assert mod.binary_search(arr, 7) == 3
    assert mod.binary_search(arr, 2) == -1


# Function 6: quicksort
def test_fn06_quicksort_basic_and_duplicates():
    arr = [3, 1, 4, 1, 5, 9, 2]
    sorted_arr = mod.quicksort(arr)
    assert sorted_arr == sorted(arr)
    # original should not be modified
    assert arr == [3, 1, 4, 1, 5, 9, 2]


# Function 7: mergesort
def test_fn07_mergesort_basic_and_empty():
    arr = [5, 2, 4, 6, 1, 3]
    assert mod.mergesort(arr) == sorted(arr)
    assert mod.mergesort([]) == []


# Function 8: group_anagrams
def test_fn08_group_anagrams_simple():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = mod.group_anagrams(words)
    # Turn each group into a sorted tuple for comparison
    sorted_groups = sorted(sorted(g) for g in groups)
    expected = sorted([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])
    expected = sorted(sorted(g) for g in expected)
    assert sorted_groups == expected


# Function 9: is_palindrome
def test_fn09_is_palindrome_variants():
    assert mod.is_palindrome("RaceCar")  # ignore_case default
    assert mod.is_palindrome("A man, a plan, a canal: Panama")
    assert not mod.is_palindrome("hello")
    # without stripping non-alnum, this is not a palindrome
    assert not mod.is_palindrome("A man, a plan, a canal: Panama", ignore_non_alnum=False)


# Function 10: longest_common_prefix
def test_fn10_longest_common_prefix_basic():
    assert mod.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert mod.longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert mod.longest_common_prefix([]) == ""


# Function 11: two_sum_indices
def test_fn11_two_sum_indices_basic_and_none():
    nums = [2, 7, 11, 15]
    # 2 + 7 = 9
    result = mod.two_sum_indices(nums, 9)
    assert result == (0, 1) or result == [0, 1]
    assert mod.two_sum_indices(nums, 100) is None


# Function 12: sliding_window_max
def test_fn12_sliding_window_max_basic_and_edge():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    assert mod.sliding_window_max(nums, 3) == [3, 3, 5, 5, 6, 7]
    assert mod.sliding_window_max([], 3) == []
    with pytest.raises(ValueError):
        mod.sliding_window_max(nums, 0)


# Function 13: longest_substring_without_repeating
def test_fn13_longest_substring_without_repeating():
    assert mod.longest_substring_without_repeating("abcabcbb") == 3
    assert mod.longest_substring_without_repeating("bbbbb") == 1
    assert mod.longest_substring_without_repeating("") == 0


# Function 14: word_count
def test_fn14_word_count_basic():
    text = "Hello, hello! World... world"
    counts = mod.word_count(text)
    assert counts["hello"] == 2
    assert counts["world"] == 2
    assert "!" not in counts


# Function 15: parse_csv_line
def test_fn15_parse_csv_line_basic_and_quotes():
    assert mod.parse_csv_line("a,b,c") == ["a", "b", "c"]
    # quoted comma and escaped quote
    line = '"a,1","b""2",c'
    assert mod.parse_csv_line(line) == ["a,1", 'b"2', "c"]


# Function 16: normalize_whitespace
def test_fn16_normalize_whitespace_basic():
    s = "  This   is\t\t a   test\n"
    assert mod.normalize_whitespace(s) == "This is a test"


# Function 17: roman_to_int
def test_fn17_roman_to_int_basic():
    assert mod.roman_to_int("III") == 3
    assert mod.roman_to_int("IV") == 4
    assert mod.roman_to_int("IX") == 9
    assert mod.roman_to_int("LVIII") == 58  # 50+5+3
    assert mod.roman_to_int("MCMXCIV") == 1994


# Function 18: int_to_roman
def test_fn18_int_to_roman_basic():
    assert mod.int_to_roman(3) == "III"
    assert mod.int_to_roman(4) == "IV"
    assert mod.int_to_roman(9) == "IX"
    assert mod.int_to_roman(58) == "LVIII"
    assert mod.int_to_roman(1994) == "MCMXCIV"


# Function 19: flatten_nested_list
def test_fn19_flatten_nested_list_basic_and_empty():
    nested = [1, [2, [3, 4], []], 5]
    assert mod.flatten_nested_list(nested) == [1, 2, 3, 4, 5]
    assert mod.flatten_nested_list([]) == []


# Function 20: chunk_list
def test_fn20_chunk_list_basic_and_error():
    data = [1, 2, 3, 4, 5]
    chunks = list(mod.chunk_list(data, 2))
    assert chunks == [[1, 2], [3, 4], [5]]
    with pytest.raises(ValueError):
        list(mod.chunk_list(data, 0))


# Function 21: rotate_matrix_90_clockwise
def test_fn21_rotate_matrix_90_clockwise_basic():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    rotated = mod.rotate_matrix_90_clockwise(matrix)
    assert rotated == [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3],
    ]


# Function 22: spiral_order
def test_fn22_spiral_order_basic_and_empty():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert mod.spiral_order(matrix) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert mod.spiral_order([]) == []


# Function 23: determinant_2x2_or_3x3
def test_fn23_determinant_2x2_or_3x3_basic_and_error():
    assert mod.determinant_2x2_or_3x3([[1, 2], [3, 4]]) == -2
    assert mod.determinant_2x2_or_3x3([[6, 1, 1],
                                       [4, -2, 5],
                                       [2, 8, 7]]) == -306
    with pytest.raises(ValueError):
        mod.determinant_2x2_or_3x3([[1]])


# Function 24: is_prime_optimized
def test_fn24_is_prime_optimized_basic():
    primes = [2, 3, 5, 7, 11, 13, 17]
    for p in primes:
        assert mod.is_prime_optimized(p)
    non_primes = [0, 1, 4, 6, 8, 9, 15]
    for n in non_primes:
        assert not mod.is_prime_optimized(n)


# Function 25: sieve_of_eratosthenes
def test_fn25_sieve_of_eratosthenes_basic():
    assert mod.sieve_of_eratosthenes(1) == []
    assert mod.sieve_of_eratosthenes(10) == [2, 3, 5, 7]


# Function 26: gcd_and_lcm
def test_fn26_gcd_and_lcm_basic_and_zero():
    g, l = mod.gcd_and_lcm(12, 18)
    assert g == 6
    assert l == 36
    g2, l2 = mod.gcd_and_lcm(0, 5)
    assert g2 == 5
    assert l2 == 0


# Function 27: factorial_iterative
def test_fn27_factorial_iterative_basic_and_error():
    assert mod.factorial_iterative(0) == 1
    assert mod.factorial_iterative(5) == 120
    with pytest.raises(ValueError):
        mod.factorial_iterative(-1)


# Function 28: combinations
def test_fn28_combinations_basic():
    items = [1, 2, 3]
    combos = mod.combinations(items, 2)
    # order of combinations may vary, so compare as sets
    assert sorted(combos) == sorted([[1, 2], [1, 3], [2, 3]])


# Function 29: permutations
def test_fn29_permutations_basic():
    items = [1, 2, 3]
    perms = mod.permutations(items)
    expected = [
        [1, 2, 3], [1, 3, 2],
        [2, 1, 3], [2, 3, 1],
        [3, 1, 2], [3, 2, 1],
    ]
    assert sorted(perms) == sorted(expected)


# Function 30: levenshtein_distance
def test_fn30_levenshtein_distance_basic():
    assert mod.levenshtein_distance("kitten", "sitting") == 3
    assert mod.levenshtein_distance("", "") == 0
    assert mod.levenshtein_distance("a", "") == 1
    assert mod.levenshtein_distance("", "abc") == 3


# Function 31: hamming_distance
def test_fn31_hamming_distance_basic_and_error():
    assert mod.hamming_distance("karolin", "kathrin") == 3
    with pytest.raises(ValueError):
        mod.hamming_distance("short", "longer")


# Function 32: jaccard_similarity
def test_fn32_jaccard_similarity_basic_and_empty():
    assert mod.jaccard_similarity({1, 2, 3}, {2, 3, 4}) == pytest.approx(2 / 4)
    # both empty -> similarity 1.0
    assert mod.jaccard_similarity([], []) == 1.0


# Function 33: validate_brackets
def test_fn33_validate_brackets_basic():
    assert mod.validate_brackets("()[]{}")
    assert mod.validate_brackets("{[()()]}")
    assert not mod.validate_brackets("(]")
    assert not mod.validate_brackets("([)]")
    assert not mod.validate_brackets("(")


# Function 34: evaluate_rpn
def test_fn34_evaluate_rpn_basic_and_error():
    tokens = ["2", "1", "+", "3", "*"]  # (2+1)*3 = 9
    assert mod.evaluate_rpn(tokens) == 9.0
    tokens2 = ["4", "13", "5", "/", "+"]
    assert mod.evaluate_rpn(tokens2) == 4 + 13 / 5
    # invalid expression should raise ValueError (per implementation intent)
    with pytest.raises(ValueError):
        mod.evaluate_rpn(["2", "+"])


# Function 35: shunting_yard
def test_fn35_shunting_yard_basic_and_mismatch():
    expr = "3 + 4 * 2 / ( 1 - 5 )"
    rpn = mod.shunting_yard(expr)
    # one valid RPN for this is: 3 4 2 * 1 5 - / +
    assert rpn == ["3", "4", "2", "*", "1", "5", "-", "/", "+"]
    # mismatched parentheses should raise
    with pytest.raises(ValueError):
        mod.shunting_yard("(1+2")


# Function 36: binary_tree_inorder
class _Node36:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def test_fn36_binary_tree_inorder_basic():
    # Tree:
    #   2
    #  / \
    # 1   3
    root = _Node36(2, _Node36(1), _Node36(3))
    assert mod.binary_tree_inorder(root) == [1, 2, 3]


# Function 37 & 38: serialize_binary_tree / deserialize_binary_tree
class _Node37:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def _tree_equals(a, b):
    if a is b:
        return True
    if not a or not b:
        return False
    return (
        a.val == b.val
        and _tree_equals(a.left, b.left)
        and _tree_equals(a.right, b.right)
    )


def test_fn37_38_serialize_and_deserialize_binary_tree():
    # Tree:
    #    1
    #   / \
    #  2   3
    #     / \
    #    4   5
    root = _Node37(
        1,
        _Node37(2),
        _Node37(3, _Node37(4), _Node37(5)),
    )
    data = mod.serialize_binary_tree(root)
    assert data == [1, 2, 3, None, None, 4, 5]
    rebuilt = mod.deserialize_binary_tree(data, _Node37)
    assert _tree_equals(root, rebuilt)
    # empty tree
    assert mod.serialize_binary_tree(None) == []
    assert mod.deserialize_binary_tree([], _Node37) is None


# Function 39: merge_intervals
def test_fn39_merge_intervals_basic_and_empty():
    intervals = [(1, 3), (2, 6), (8, 10), (15, 18)]
    assert mod.merge_intervals(intervals) == [(1, 6), (8, 10), (15, 18)]
    assert mod.merge_intervals([]) == []


# Function 40: schedule_max_non_overlapping
def test_fn40_schedule_max_non_overlapping_basic():
    intervals = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7)]
    result = mod.schedule_max_non_overlapping(intervals)
    # One optimal subset is (1,3), (3,5), (5,7)
    assert result == [(1, 3), (3, 5), (5, 7)]


# Function 41: knapsack_01
def test_fn41_knapsack_01_basic():
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    # take items 2 and 3 -> value 220
    assert mod.knapsack_01(values, weights, capacity) == 220


# Function 42: coin_change_min_coins
def test_fn42_coin_change_min_coins_basic_and_impossible():
    coins = [1, 2, 5]
    assert mod.coin_change_min_coins(coins, 11) == 3  # 5+5+1
    assert mod.coin_change_min_coins(coins, 3) == 2   # 1+2
    assert mod.coin_change_min_coins([2], 3) == -1


# Function 43: bfs_shortest_path_in_grid
def test_fn43_bfs_shortest_path_in_grid_basic_and_blocked():
    grid = [
        [1, 1, 1],
        [0, 1, 0],
        [1, 1, 1],
    ]
    # shortest path from (0,0) to (2,2) has length 4
    assert mod.bfs_shortest_path_in_grid(grid, (0, 0), (2, 2)) == 4
    # blocked start or goal
    grid2 = [
        [0, 1],
        [1, 1],
    ]
    assert mod.bfs_shortest_path_in_grid(grid2, (0, 0), (1, 1)) == -1


# Function 44: count_islands
def test_fn44_count_islands_basic_and_empty():
    grid = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1],
        [0, 0, 0, 0],
    ]
    # islands: top-left cluster, and cluster at right
    assert mod.count_islands(grid) == 2
    assert mod.count_islands([]) == 0


# Function 45: sudoku_is_valid
def test_fn45_sudoku_is_valid_basic_and_invalid():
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
    assert mod.sudoku_is_valid(valid_board)

    invalid_board = [row[:] for row in valid_board]
    invalid_board[0][0] = "6"  # duplicate 6 in row/column/subgrid
    assert not mod.sudoku_is_valid(invalid_board)
