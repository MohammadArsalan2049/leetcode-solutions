# Koko Eating Bananas — notes

Solved 2026-12-04 (LeetCode 875, Medium). Accepted 130/130, 177 ms, 20.75 MB.

## Approach (in your own words)
I binary search on the answer, not the array. The speed k ranges from 1 to the biggest pile. For a trial speed I work out the hours as the sum of ceil(p / k) over all piles — if that fits in h hours, the speed works and I try slower, otherwise I go faster. When the range closes to one speed, that is the minimum that works.

## Complexity
- Time: O(n log max) — each trial speed scans all piles, and the speed range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- This is binary search on the answer — the array is not sorted by speed, the speed range itself is what I search.
- Ceil without floats: `(p + k - 1) // k` gives the integer ceil of `p / k`.
- The loop is `left < right` like 153 and 162, not `left <= right` like 704 and 33 — I am narrowing to a boundary (the minimum working speed), not checking an exact value.
- 177 ms beats 45.07% and 20.75 MB beats 6.54%. The solution is O(n log max), which is optimal, and the beats percentage is a noisy percentile, not a grade.
