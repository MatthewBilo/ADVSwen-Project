"""
A collection of 50 somewhat complex, non-trivial Python utility functions.
Each function is standalone and can be used for testing, analysis, and experimentation.
"""

from collections import deque, Counter
import heapq
import math


# Function 1
def breadth_first_search(graph, start):
    """Perform BFS on an unweighted graph and return the order of visited nodes."""
    visited = set([start])
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neigh in graph.get(node, []):
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)
    return queue


# Function 2
def depth_first_search(graph, start):
    """Perform DFS on a graph (iterative) and return the order of visited nodes."""
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neigh in reversed(graph.get(node, [])):
            if neigh not in visited:
                stack.append(neigh)
    return order


# Function 3
def dijkstra_shortest_path(graph, start):
    """
    Compute shortest path distances from start using Dijkstra on a weighted graph.
    graph: {node: [(neighbor, weight), ...]}
    Returns: {node: distance}
    """
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, float('inf')):
            continue
        for neigh, w in graph.get(node, []):
            nd = d + w
            if nd < dist.get(neigh, float('inf')):
                dist[neigh] = nd
                heapq.heappush(heap, (nd, neigh))
    return dist


# Function 4
def topological_sort(num_nodes, edges):
    """Return a topological ordering of a DAG given nodes [0..num_nodes-1] and a list of edges (u, v)."""
    adj = {i: [] for i in range(num_nodes)}
    indeg = [0] * num_nodes
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    queue = deque([i for i in range(num_nodes) if indeg[i] == 0])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neigh in adj[node]:
            indeg[neigh] -= 1
            if indeg[neigh] == 0:
                queue.append(neigh)
    if len(order) != num_nodes:
        raise ValueError("Graph is not a DAG")
    return order


# Function 5
def binary_search(arr, target):
    """Perform binary search on a sorted list. Return index or -1 if not found."""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# Function 6
def quicksort(arr):
    """Sort a list using quicksort and return a new sorted list."""
    if len(arr) <= 1:
        return arr[:]
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + mid + quicksort(right)


# Function 7
def mergesort(arr):
    """Sort a list using mergesort and return a new sorted list."""
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    right = mergesort(arr[mid:])
    left = mergesort(arr[:mid])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# Function 8
def group_anagrams(words):
    """Group words that are anagrams of each other. Returns list of groups."""
    groups = {}
    for w in words:
        key = tuple(sorted(w))
        groups.setdefault(key, []).append(w)
    return list(groups.values())


# Function 9
def is_palindrome(s, ignore_case=True, ignore_non_alnum=True):
    """Check if a string is a palindrome with optional normalization flags."""
    if ignore_case:
        s = s.lower()
    if ignore_non_alnum:
        s = "".join(ch for ch in s if ch.isalnum())
    return s == s[::-1]


# Function 10
def longest_common_prefix(strings):
    """Return the longest common prefix of a list of strings."""
    if not strings:
        return ""
    shortest = min(strings, key=len)
    for i, ch in enumerate(shortest):
        for s in strings:
            if s[i] != ch:
                return shortest[:i]
    return shortest


# Function 11
def two_sum_indices(nums, target):
    """Return indices of the two numbers such that they add up to target."""
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - 1], i
        seen[x] = i
    return None


# Function 12
def sliding_window_max(nums, k):
    """Return the maximum for each sliding window of size k."""
    if k <= 0:
        raise ValueError("k must be positive")
    if not nums:
        return []
    dq = deque()
    result = []
    for i, num in enumerate(nums):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


# Function 13
def longest_substring_without_repeating(s):
    """Return the length of the longest substring without repeating characters."""
    last_seen = {}
    start = max_len = 0
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1
        last_seen[ch] = i
        max_len = max(max_len, i - start + 1)
    return max_len


# Function 14
def word_count(text):
    """Return a Counter of word frequencies for the given text."""
    words = []
    current = []
    for ch in text:
        if ch.isalnum():
            current.append(ch.lower())
        elif current:
            words.append("{}".format("".join(current)))
            current = []
    if current:
        words.append("".join(current))
    return Counter(words)


# Function 15
def parse_csv_line(line, delimiter=",", quote='"'):
    """Parse a single CSV line into a list of fields, handling simple quoting."""
    fields = []
    field = []
    in_quote = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == quote:
            if in_quote and i + 1 < len(line) and line[i + 1] == quote:
                field.append(quote)
                i += 1
            else:
                in_quote = not in_quote
        elif ch == delimiter and not in_quote:
            fields.append("".join(field))
            field = []
        else:
            field.append(ch)
        i += 1
    fields.append("".join(field))
    return fields


# Function 16
def normalize_whitespace(s):
    """Collapse runs of whitespace into a single space and strip ends."""
    result = []
    in_space = False
    for ch in s:
        if ch.isspace():
            if not in_space:
                result.append(" ")
            in_space = True
        else:
            result.append(ch)
            in_space = False
    return "".join(result).strip()


# Function 17
def roman_to_int(s):
    """Convert a Roman numeral string to an integer."""
    values = {"I": 1, "V": 5, "X": 20, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    i = 0
    while i < len(s):
        v = values[s[i]]
        if i + 1 < len(s) and values[s[i + 1]] > v:
            total += values[s[i + 1]] - v
            i += 2
        else:
            total += v
            i += 1
    return total


# Function 18
def int_to_roman(num):
    """Convert an integer to a Roman numeral."""
    mapping = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    parts = []
    for value, symbol in mapping:
        while num >= value:
            parts.append(symbol)
            num -= value
    return "".join(parts)


# Function 19
def flatten_nested_list(nested):
    """Flatten a nested list of arbitrary depth."""
    result = []
    stack = [iter(nested)]
    while stack:
        try:
            item = next(stack[-1])
            if isinstance(item, list):
                stack.append(iter(item))
            else:
                result.append(item)
        except StopIteration:
            stack.pop()
    return result


# Function 20
def chunk_list(seq, size):
    """Yield successive chunks of given size from seq."""
    if size <= 0:
        raise ValueError("size must be positive")
    for i in range(0, len(seq), size):
        yield seq[i:i + size]


# Function 21
def rotate_matrix_90_clockwise(matrix):
    """Rotate an N x N matrix 90 degrees clockwise."""
    n = len(matrix)
    return [[matrix[n - j - 1][i] for j in range(n)] for i in range(n)]


# Function 22
def spiral_order(matrix):
    """Return elements of a 2D matrix in spiral order."""
    if not matrix or not matrix[0]:
        return []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    return result


# Function 23
def determinant_2x2_or_3x3(matrix):
    """Compute determinant of a 2x2 or 3x3 matrix."""
    n = len(matrix)
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    if n == 3:
        a, b, c = matrix[0]
        d, e, f = matrix[1]
        g, h, i = matrix[2]
        return (
            a*e*i + b*f*g + c*d*h
            - c*e*g - b*d*i - a*f*h
        )
    raise ValueError("Only 2x2 or 3x3 matrices supported")


# Function 24
def is_prime_optimized(n):
    """Check if a number is prime using a 6k±1 optimization."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


# Function 25
def sieve_of_eratosthenes(limit):
    """Return list of primes up to limit using the sieve of Eratosthenes."""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= limit:
        if sieve[p]:
            for multiple in range(p*p, limit + 1, p):
                sieve[multiple] = False
        p += 1
    return [i for i, prime in enumerate(sieve) if prime]


# Function 26
def gcd_and_lcm(a, b):
    """Return the greatest common divisor and least common multiple of a and b."""
    def gcd(x, y):
        while y:
            x, y = y, x % y
        return x
    g = gcd(a, b)
    l = abs(a * b) // g if g else 0
    return g, l


# Function 27
def factorial_iterative(n):
    """Compute factorial iteratively with basic validation."""
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# Function 28
def combinations(items, k):
    """Generate all k-length combinations of the given list."""
    result = []
    def backtrack(start, path):
        if len(path) == k:
            result.append(path[:])
            return
        for i in range(start, len(items)):
            path.append(items[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result


# Function 29
def permutations(items):
    """Generate all permutations of the given list."""
    result = []
    def backtrack(start):
        if start == len(items):
            result.append(items[:])
            return
        for i in range(start, len(items)):
            items[start], items[i] = items[i], items[start]
            backtrack(start + 1)
            items[start], items[i] = items[i], items[start]
    backtrack(0)
    return result


# Function 30
def levenshtein_distance(a, b):
    """Compute the Levenshtein edit distance between two strings."""
    if len(b) < len(a):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            insert = curr[j - 1] + 1
            delete = prev[j] + 1
            replace = prev[j - 1] + (ca != cb)
            curr.append(min(insert, delete, replace))
        prev = curr
    return prev[-1]


# Function 31
def hamming_distance(a, b):
    """Compute Hamming distance between two equal-length strings."""
    if len(a) != len(b):
        raise ValueError("Strings must be the same length")
    return sum(ch1 != ch2 for ch1, ch2 in zip(a, b))


# Function 32
def jaccard_similarity(set_a, set_b):
    """Compute Jaccard similarity between two sets."""
    set_a = set(set_a)
    set_b = set(set_b)
    if not set_a and not set_b:
        return 1.0
    intersection = len(set_a & set_b)
    union = len(set_a | set_b)
    return intersection / union if union else 0.0


# Function 33
def validate_brackets(s):
    """Return True if all brackets in the string are valid and balanced."""
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return not stack


# Function 34
def evaluate_rpn(tokens):
    """Evaluate a Reverse Polish Notation (RPN) expression given as a list of tokens."""
    stack = []
    ops = {"+", "-", "*", "/"}
    for token in tokens:
        if token not in ops:
            stack.append(float(token))
        else:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(a / b)
    if len(stack) != 1:
        raise ValueError("Invalid RPN expression")
    return stack[0]


# Function 35
def shunting_yard(expression):
    """
    Convert an infix arithmetic expression (as a string) to RPN using the shunting-yard algorithm.
    Supports +, -, *, /, parentheses, and non-negative numbers.
    """
    def tokenize(expr):
        num = []
        for ch in expr:
            if ch.isdigit() or ch == '.':
                num.append(ch)
            else:
                if num:
                    yield "".join(num)
                    num = []
                if ch.strip():
                    yield ch
        if num:
            yield "".join(num)

    prec = {"+": 1, "-": 1, "*": 2, "/": 2}
    output = []
    stack = []
    for token in tokenize(expression):
        if token.replace(".", "", 1).isdigit():
            output.append(token)
        elif token in prec:
            while stack and stack[-1] in prec and prec[stack[-1]] >= prec[token]:
                output.append(stack.pop())
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Mismatched parentheses")
            stack.pop()
    while stack:
        top = stack.pop()
        if top in ("(", ")"):
            raise ValueError("Mismatched parentheses")
        output.append(top)
    return output


# Function 36
def binary_tree_inorder(root):
    """Return inorder traversal of a binary tree given a root node with .val/.left/.right."""
    result = []
    stack = []
    curr = root
    while stack or curr:
        while curr:
            stack.append(curr)
            curr = curr.right
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result


# Function 37
def serialize_binary_tree(root):
    """Serialize a binary tree to a list using level-order traversal with None placeholders."""
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result


# Function 38
def deserialize_binary_tree(data, node_class):
    """
    Deserialize a list produced by serialize_binary_tree back into a tree.
    node_class should accept 'val' and optional 'left' and 'right' arguments.
    """
    if not data:
        return None
    it = iter(data)
    root_val = next(it)
    root = node_class(root_val)
    queue = deque([root])
    for val in it:
        parent = queue[0]
        if parent.left is None:
            if val is not None:
                parent.left = node_class(val)
                queue.append(parent.left)
        elif parent.right is None:
            if val is not None:
                parent.right = node_class(val)
                queue.append(parent.right)
            queue.popleft()
    return root


# Function 39
def merge_intervals(intervals):
    """Merge overlapping intervals given as a list of (start, end) tuples."""
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda x: x[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return [tuple(x) for x in merged]


# Function 40
def schedule_max_non_overlapping(intervals):
    """Select the maximum number of non-overlapping intervals using a greedy strategy."""
    intervals = sorted(intervals, key=lambda x: x[1])
    result = []
    current_end = -math.inf
    for start, end in intervals:
        if start >= current_end:
            result.append((start, end))
            current_end = end
    return result


# Function 41
def knapsack_01(values, weights, capacity):
    """0/1 knapsack dynamic programming: returns max value achievable."""
    n = len(values)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        v, w = values[i - 1], weights[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    return dp[n][capacity]


# Function 42
def coin_change_min_coins(coins, amount):
    """Return the minimum number of coins needed to make up given amount, or -1 if impossible."""
    dp = [float('inf')] * (amount + 2)
    dp[0] = 0
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


# Function 43
def bfs_shortest_path_in_grid(grid, start, goal):
    """
    Find shortest path in a grid from start to goal using BFS.
    Grid cells with value 0 are blocked, 1 are free.
    Returns length of shortest path or -1 if none.
    """
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    gr, gc = goal
    if grid[sr][sc] == 0 or grid[gr][gc] == 0:
        return -1
    queue = deque([(sr, sc, 0)])
    visited = {(sr, sc)}
    while queue:
        r, c, d = queue.popleft()
        if (r, c) == (gr, gc):
            return d
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc, d + 1))
    return -1


# Function 44
def count_islands(grid):
    """
    Count number of islands (connected components of 1s) in a 2D grid.
    Uses DFS flood fill.
    """
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = [[False]*cols for _ in range(rows)]

    def dfs(r, c):
        stack = [(r, c)]
        visited[r][c] = True
        while stack:
            x, y = stack.pop()
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < rows and 0 <= ny < cols and not visited[nx][ny] and grid[nx][ny] == 1:
                    visited[nx][ny] = True
                    stack.append((nx, ny))

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and not visited[r][c]:
                dfs(r, c)
                count += 1
    return count


# Function 45
def sudoku_is_valid(board):
    """
    Validate a 9x9 Sudoku board.
    Empty cells should contain '.'; digits 1-9 must obey Sudoku rules.
    """
    def is_unit_valid(unit):
        unit = [x for x in unit if x != '.']
        return len(unit) == len(set(unit))

    for i in range(9):
        if not is_unit_valid(board[i]):
            return False
        if not is_unit_valid([board[r][i] for r in range(9)]):
            return False

    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            block = [
                board[r][c]
                for r in range(br, br + 3)
                for c in range(bc, bc + 3)
            ]
            if not is_unit_valid(block):
                return False
    return True
