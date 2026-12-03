# Search in Rotated Sorted Array — notes

Solved 2026-12-03 (LeetCode 33, Medium). Accepted 198/198, 1 ms, 19.07 MB.

## Approach (in your own words)
I binary search, but first I work out which half is sorted. After a rotation, one half of any middle is always sorted. If nums[left] is less than or equal to nums[mid], the left half is sorted — if the target sits inside it, I search left, otherwise I search right. If the right half is the sorted one, I do the mirror: if the target sits inside it, I search right, otherwise I search left. If I ever hit the target at mid, I return its index; if the loop ends, I return -1.

## Complexity
- Time: O(log n) — the range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The test `nums[left] <= nums[mid]` needs the `<=`, not `<` — when left and mid are the same element, the left half is still sorted.
- The target checks are strict on one side: `nums[left] <= target < nums[mid]` — mid is already checked and ruled out, so it is excluded from the range.
- The loop is `left <= right` like 704 and 74, not `left < right` like 278 and 153 — I am checking an exact value, not narrowing to a boundary.
- 1 ms beats 9.27% and 19.07 MB beats 98.64%. The solution is O(log n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
