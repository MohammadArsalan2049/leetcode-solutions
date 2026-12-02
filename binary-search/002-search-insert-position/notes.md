# Search Insert Position — notes

Solved 2026-12-02 (LeetCode 35, Easy). Accepted 68/68, 0 ms, 19.85 MB.

## Approach (in your own words)
I run the same binary search as 704: left and right pointers, check the middle, move past it on the side the target cannot be on. If I find the target I return its index. If the loop ends, left is exactly where the target belongs — everything before it is smaller and everything from it on is bigger — so I return left.

## Complexity
- Time: O(log n) — the search space halves every step.
- Space: O(1) — just three numbers.

## What tripped me up / what I learned
- The whole problem is one line: `return left`. The search is identical to 704; only the "not found" answer changes.
- Tracing it on paper is what makes it click: with target 2 in [1,3,5,6], left ends at index 1 — the gap between 1 and 3, exactly where 2 belongs.
- 0 ms beats 100% and 19.85 MB beats 52.44%. That is fine — the solution is O(log n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
