# Time Based Key-Value Store — notes

Solved 2026-12-08 (LeetCode 981, Medium). Accepted 56/56, 192 ms, 68.63 MB.

## Approach (in your own words)
I keep a dictionary from each key to a list of `(timestamp, value)` pairs. Because `set` timestamps arrive strictly increasing, every list is already sorted, so `set` is just an append. For `get`, I binary search that key's list for the largest timestamp `<=` the one asked for: when the middle pair is old enough I remember its value and keep searching right for a newer one, otherwise I search left. If no pair is old enough, the answer is `""`.

## Complexity
- Time: O(1) amortized per `set` (append), O(log n) per `get` (binary search).
- Space: O(n) — one stored pair per `set` call.

## What tripped me up / what I learned
- The class is named `TimeMap`, not `Solution` — the driver calls `TimeMap()`, `set` and `get` directly.
- The "timestamps are strictly increasing" line in the constraints is the whole trick: it is what makes the per-key lists sorted without any extra work.
- 192 ms beats 56.93% and 68.63 MB beats 85.20%. The solution is judged by correctness and complexity, not the beats percentage.
