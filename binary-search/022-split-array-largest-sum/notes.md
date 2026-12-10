# Split Array Largest Sum — notes

Solved 2026-12-10 (LeetCode 410, Hard). Accepted 35/35, 4 ms, 19.41 MB.

## Approach (in your own words)
I binary search the answer itself, not an index. The smallest the largest subarray sum can be is `max(nums)` and the biggest is `sum(nums)`. For a candidate limit I run a greedy check: I walk through the array keeping a running sum and start a new subarray whenever adding the next number would cross the limit, then count the subarrays. If I need `k` or fewer subarrays, the limit works and I try smaller; if I need more, the limit is too small. The check is O(n) and the search runs O(log sum) times.

## Complexity
- Time: O(n log S), where S is the sum of the array — one O(n) greedy check per binary search step.
- Space: O(1) extra.

## What tripped me up / what I learned
- This is the same "binary search on the answer" pattern as Koko Eating Bananas and Capacity To Ship Packages — once I saw the feasibility check was greedy and monotonic, the rest fell into place.
- The edge that matters: `lo` starts at `max(nums)`, not 0 — a single element alone can never be split, so no limit below the biggest element can ever work.
- 4 ms beats 20.83% and 19.41 MB beats 11.64%. The solution is judged by correctness and complexity, not the beats percentage.
