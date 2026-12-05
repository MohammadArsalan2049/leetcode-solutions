# Capacity To Ship Packages Within D Days — notes

Solved 2026-12-05 (LeetCode 1011, Medium). Accepted 90/90, 230 ms, 23.76 MB.

## Approach (in your own words)
I binary search on the answer, not the array — the ship's capacity ranges from the heaviest single package to the sum of all weights. For a trial capacity I walk the weights in order, loading the current day until the next package would overflow, then I start a new day. If the days I need fit in `days`, the capacity works and I try smaller, otherwise I go bigger. When the range closes to one capacity, that is the minimum that works.

## Complexity
- Time: O(n log sum) — each trial capacity scans all weights, and the capacity range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- This is the same pattern as Koko (875): binary search on the answer, with a check function that decides whether a trial value works.
- The check has to respect the order — packages ship in the order given, you cannot reorder them to pack better.
- The range ends come from the problem itself: low is `max(weights)` because the ship must carry the heaviest package, high is `sum(weights)` because that ships everything in one day.
- 230 ms beats 37.26% and 23.76 MB beats 80.42%. The solution is O(n log sum), which is optimal, and the beats percentage is a noisy percentile, not a grade.
