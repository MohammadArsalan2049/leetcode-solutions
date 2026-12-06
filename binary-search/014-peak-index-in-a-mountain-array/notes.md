# Peak Index in a Mountain Array — notes

Solved 2026-12-06 (LeetCode 852, Medium). Accepted 44/44, 0 ms, 31.39 MB.

## Approach (in your own words)
I binary search on the peak's position. At the middle I compare `arr[mid]` with `arr[mid + 1]`: if it is smaller I am still climbing, so the peak is to the right and I move `lo` past mid; otherwise I am on the way down or on the peak itself, so I move `hi` down to mid. When the range closes to one index, that is the peak.

## Complexity
- Time: O(log n) — the search range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- This is the same skeleton as 162 Find Peak Element, but the mountain guarantee makes it cleaner — there is exactly one peak, so I only need to check the right neighbour instead of both.
- The key insight is that one comparison (`arr[mid]` vs `arr[mid + 1]`) is enough to tell which side of the peak I am on.
- 0 ms beats 100.00% and 31.39 MB beats 40.93%. The solution is O(log n), which is what the problem asks for.
