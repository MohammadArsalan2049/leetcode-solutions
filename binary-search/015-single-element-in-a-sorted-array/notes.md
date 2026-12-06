# Single Element in a Sorted Array — notes

Solved 2026-12-06 (LeetCode 540, Medium). Accepted 18/18, 0 ms, 27.02 MB.

## Approach (in your own words)
I binary search on the single element's position. Before it, pairs start at even indices; after it, everything shifts by one, so pairs start at odd indices. I force `mid` to be even so it is always the first element of a pair, then compare it with `nums[mid + 1]`: if they match, the pair is intact and the single element is to the right, so I jump `lo` past the pair; if they don't match, the pair is broken and the single element is at `mid` or to the left, so I pull `hi` down to `mid`. When the range closes to one index, that is the single element.

## Complexity
- Time: O(log n) — the search range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The parity trick is the whole problem: pairs start at even indices before the single element and at odd indices after it — the shift is the signal binary search reads.
- Forcing `mid` even keeps the check clean: `mid` is always a pair's first element, so I only ever compare `nums[mid]` with `nums[mid + 1]`.
- The loop is `lo < hi` like 852 and 162 — narrowing to a boundary, not tracking a best answer like 69.
- 0 ms beats 100.00% and 27.02 MB beats 51.44%. The solution is O(log n) time and O(1) space, which is what the problem asks for.
