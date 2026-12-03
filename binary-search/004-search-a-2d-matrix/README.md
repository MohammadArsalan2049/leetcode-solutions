# Search a 2D Matrix — LeetCode 74 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
You are given an `m x n` integer matrix with the following two properties:
- Each row is sorted in non-decreasing order.
- The first integer of each row is greater than the last integer of the previous row.

Given an integer `target`, return `true` if `target` is in the matrix, and `false` otherwise.

You must write a solution in `O(log(m * n))` time complexity.

## Examples
1. `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3` → `true`
2. `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13` → `false`

## Constraints
- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 100`
- `-10^4 <= matrix[i][j], target <= 10^4`

## Hints (read one at a time — try before reading the next)
1. **Two sorted properties, one sorted list:** each row is sorted, and each row starts after the previous one ends. What does the matrix look like if you read it row by row?
2. **The tool:** binary search over a flat index from `0` to `m * n - 1` — the same binary search as 704, just on a virtual array.
3. **The mapping:** a flat index `mid` becomes `row = mid // n` and `col = mid % n`. Which one is the row and which is the column?
4. **The loop condition:** `left <= right`, like 704 — you are checking an exact value, not narrowing to a boundary like 278.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why does the flat mapping work here — what would break if rows overlapped?
- Why `left <= right` here, when 278 used `left < right`?
