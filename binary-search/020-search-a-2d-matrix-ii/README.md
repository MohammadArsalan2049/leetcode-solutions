# Search a 2D Matrix II — LeetCode 240 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Write an efficient algorithm that searches for a value `target` in an `m x n` integer matrix `matrix`. This matrix has the following properties:
- Integers in each row are sorted in ascending from left to right.
- Integers in each column are sorted in ascending from top to bottom.

## Examples
1. `matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]], target = 5` → `true`
2. Same matrix, `target = 20` → `false`

## Constraints
- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 300`
- `-10^9 <= matrix[i][j] <= 10^9`
- All the integers in each row are sorted in ascending order.
- All the integers in each column are sorted in ascending order.
- `-10^9 <= target <= 10^9`

## Hints (read one at a time — try before reading the next)
1. **The matrix is not sorted as one flat list:** unlike problem 74, you cannot binary search the whole matrix — but each row and each column is sorted.
2. **Start at the top-right corner:** that cell is the smallest in its column and the largest in its row, so one comparison tells you which direction to move.
3. **Each step kills a whole row or column:** if the corner value is bigger than the target, move left; if smaller, move down — the target cannot be in the eliminated row or column.
