# Find the Smallest Divisor Given a Threshold — notes

Solved 2026-12-06 (LeetCode 1283, Medium). Accepted 71/71, 167 ms, 24.47 MB.

## Approach (in your own words)
I binary search on the answer — the divisor, from 1 to the biggest number in the array. For a trial divisor I add up the ceiling of each element divided by it, using `(n + d - 1) // d` so I never touch floats. If the sum is within the threshold the divisor works and I try smaller, otherwise I go bigger. When the range closes to one value, that is the smallest divisor that works. It works because if a divisor works, every bigger one works too — each ceiling only shrinks as the divisor grows.

## Complexity
- Time: O(n log max) — each trial divisor scans the whole array, and the divisor range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- This is the same pattern as Koko (875), 1011 and 1482: binary search on the answer, with a check function that decides whether a trial value works.
- The ceiling trick `(n + d - 1) // d` is worth remembering — it avoids floating point entirely.
- The loop is `lo < hi` like 875, 1011 and 1482, not `lo <= hi` like 69 — I am narrowing to a boundary (the smallest working divisor), not tracking a best answer.
- 167 ms beats 11.03% and 24.47 MB beats 29.97%. The solution is O(n log max), which is optimal, and the beats percentage is a noisy percentile, not a grade.
