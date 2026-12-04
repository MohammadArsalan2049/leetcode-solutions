# Find First and Last Position of Element in Sorted Array — notes

Solved 2026-12-04 (LeetCode 34, Medium). Accepted 88/88, 0 ms, 20.33 MB.

## Approach (in your own words)
I run binary search twice with one helper. The helper takes a flag: when I hit the target I record the index, then keep searching left if I want the first position, or right if I want the last. If the target is not in the array, both calls return -1.

## Complexity
- Time: O(log n) — two binary searches, each halves the range every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- A plain binary search only finds *a* copy of the target — on a hit I must record it and keep narrowing instead of returning straight away.
- The two searches are the same code except for which side they keep after a hit, so one helper with a flag covers both.
- The loop is `left <= right` like 704 and 33, not `left < right` like 153 and 162 — I am checking an exact value, not narrowing to a boundary.
- 0 ms beats 100% and 20.33 MB beats 93.06%.
