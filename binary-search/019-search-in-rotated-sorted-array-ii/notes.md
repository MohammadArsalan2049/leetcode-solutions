# Search in Rotated Sorted Array II — notes

Solved 2026-12-08 (LeetCode 81, Medium). Accepted 286/286, 0 ms, 19.74 MB.

## Approach (in your own words)
I do the same rotated-array binary search as problem 33: at each step I check which half is sorted and whether the target falls inside it. The only new case is when `nums[left] == nums[mid] == nums[right]` — then I cannot tell which half is sorted, so I shrink both ends by one and try again. If `nums[mid]` equals the target I return `true`; if the loop ends, the target is not there.

## Complexity
- Time: O(n) worst case — with all values equal, every step shrinks by one; O(log n) on average when duplicates are rare.
- Space: O(1) — just a few pointers.

## What tripped me up / what I learned
- Duplicates break the "which half is sorted" test from 33 — that is the whole point of this problem.
- The fix is small: when the two ends and the middle are all equal, move both ends in by one instead of guessing a half.
- 0 ms beats 100.00% and 19.74 MB beats 19.47%. The solution is judged by correctness and complexity, not the beats percentage — but the logic is the same shape as 33 with one extra guard.
