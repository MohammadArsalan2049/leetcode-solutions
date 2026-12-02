# First Bad Version — notes

Solved 2026-12-02 (LeetCode 278, Easy). Accepted 24/24, 41 ms, 19.07 MB.

## Approach (in your own words)
I run binary search for a boundary instead of an exact value. I keep left at 1 and right at n, and check the middle with isBadVersion: if it is bad, the first bad version is at mid or earlier, so right becomes mid; if it is good, it is after mid, so left becomes mid + 1. I loop while left is less than right, and when they meet, that version is the first bad one.

## Complexity
- Time: O(log n) — the range halves every step, so only O(log n) calls to isBadVersion.
- Space: O(1) — just three numbers.

## What tripped me up / what I learned
- The loop is `left < right`, not `left <= right` like 704. I am narrowing to a single version, not checking an exact match — with `<=` the loop would not stop at the boundary.
- The update is `right = mid`, not `right = mid - 1`. Mid itself might be the first bad version, so it cannot be excluded — unlike 704, where mid was already checked and ruled out.
- 41 ms beats 90.54% and 19.07 MB beats 63.75%. That is fine — the solution is O(log n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
