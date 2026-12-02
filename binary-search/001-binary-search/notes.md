# Binary Search — notes

Solved 2026-12-02 (LeetCode 704, Easy). Accepted 47/47, 0 ms, 20.41 MB.

## Approach (in your own words)
I keep two pointers, left and right, on the sorted array. Each step I look at the middle: if it is the target I am done, if it is smaller the target must be on the right half so I move left past the middle, and if it is bigger I move right before the middle. Every step throws away half the array, so the search is logarithmic.

## Complexity
- Time: O(log n) — the search space halves every step.
- Space: O(1) — just three numbers.

## What tripped me up / what I learned
- The loop condition is `left <= right`, not `<`. With `<`, a single-element range would never be checked.
- The updates are `left = mid + 1` and `right = mid - 1` — the middle itself is already checked, so it must be excluded, or the loop can spin forever on a two-element range.
- 0 ms beats 100% and 20.41 MB beats 48.50%. That is fine — the solution is O(log n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
