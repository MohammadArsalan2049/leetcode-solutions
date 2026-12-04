# Find Peak Element — notes

Solved 2026-12-04 (LeetCode 162, Medium). Accepted 79/79, 0 ms, 19.18 MB.

## Approach (in your own words)
I binary search, but instead of looking for a target I compare mid with its right neighbour. If nums[mid] is bigger than nums[mid + 1], the peak has to be on the left side including mid, because the values fall as I move right. Otherwise the peak has to be on the right side. Each step halves the range, and when the range closes to one index, that index is a peak.

## Complexity
- Time: O(log n) — the range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- There is no target to search for — the comparison is mid against mid + 1, and that alone decides which half to keep.
- The loop is `left < right` like 153 and 278, not `left <= right` like 704 and 33 — I am narrowing to a boundary (the peak), not checking an exact value.
- `nums[mid + 1]` is always safe here because with `left < right`, mid can never be the last index.
- 0 ms beats 100% and 19.18 MB beats 74.58%.
