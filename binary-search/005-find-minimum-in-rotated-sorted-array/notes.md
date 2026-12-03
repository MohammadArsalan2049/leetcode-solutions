# Find Minimum in Rotated Sorted Array — notes

Solved 2026-12-03 (LeetCode 153, Medium). Accepted 150/150, 0 ms, 19.34 MB.

## Approach (in your own words)
I binary search for the pivot, the minimum. The array is two sorted halves stuck together, and the minimum is where the second half starts. I compare the middle with the right end: if nums[mid] is bigger than nums[right], the minimum is after mid, so left becomes mid + 1; otherwise the minimum is at mid or before it, so right becomes mid. I loop while left is less than right, and when they meet, nums[left] is the minimum.

## Complexity
- Time: O(log n) — the range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- There is no target here — I compare mid with the right end, not with a value I am looking for. Comparing with the left end would not work, because the left half can be either side of the pivot.
- The loop is `left < right` like 278, not `left <= right` like 704 and 74 — I am narrowing to a single element, the boundary, not checking an exact value.
- The update is `right = mid`, not `right = mid - 1`. Mid itself might be the minimum, so it cannot be excluded.
- 0 ms beats 100% and 19.34 MB beats 40.81%. The solution is O(log n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
