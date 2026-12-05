# Minimum Number of Days to Make m Bouquets — notes

Solved 2026-12-05 (LeetCode 1482, Medium). Accepted 95/95, 323 ms, 32.88 MB.

## Approach (in your own words)
I binary search on the answer — the day, from 1 to the latest bloom day. For a trial day I walk the garden counting consecutive flowers that have bloomed by that day; every time the count hits k that is one bouquet, so I reset the count and keep going. If I reach m bouquets the day works and I try earlier, otherwise I go later. When the range closes to one day, that is the earliest day that works. First I check the impossible case: if m * k > n there are not enough flowers at all, so I return -1.

## Complexity
- Time: O(n log max) — each trial day scans the whole garden, and the day range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- This is the same pattern as Koko (875) and 1011: binary search on the answer, with a check function that decides whether a trial value works.
- The check has to respect adjacency — a bouquet needs k flowers next to each other, so a non-bloomed flower resets the running count to zero.
- The loop is `lo < hi` like 875 and 1011, not `lo <= hi` like 69 — I am narrowing to a boundary (the earliest working day), not tracking a best answer.
- 323 ms beats 56.63% and 32.88 MB beats 5.63%. The solution is O(n log max), which is optimal, and the beats percentage is a noisy percentile, not a grade.
