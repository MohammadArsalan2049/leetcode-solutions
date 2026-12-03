# Search a 2D Matrix — notes

Solved 2026-12-03 (LeetCode 74, Medium). Accepted 133/133, 0 ms, 19.26 MB.

## Approach (in your own words)
I treat the whole matrix as one flat sorted list. Each row is sorted, and each row starts after the previous row ends, so reading the matrix row by row gives a sorted list of m*n numbers. I binary search a flat index from 0 to m*n - 1, and I map the middle back to the matrix with row = mid // n and col = mid % n. If the value at that cell equals the target I return True; if it is smaller I search the right half, if bigger the left half. If the loop ends, the target is not there.

## Complexity
- Time: O(log(m*n)) — the flat range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The trick is the mapping: mid // n gives the row and mid % n gives the column. Mixing them up would read the wrong cell.
- The loop is `left <= right` like 704, not `left < right` like 278 — I am checking an exact value, not narrowing to a boundary.
- 0 ms beats 100% and 19.26 MB beats 93.65%. The solution is O(log(m*n)), which is optimal, and the beats percentage is a noisy percentile, not a grade.
