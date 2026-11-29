# 3Sum Closest — notes

Solved 2026-11-29 (LeetCode 16, Medium). Accepted 110/110, 353 ms, 19.02 MB.

## Approach (in your own words)
I sort the array first, then fix one number at a time, exactly like
3Sum. For each fixed number I use two pointers on the rest. The
difference from 3Sum is that there is no exact value to hit — so
instead of looking for a match, I track the closest sum I have seen
so far by comparing absolute differences from the target. If the
current sum is below the target I move the left pointer in, if it
is above I move the right pointer in, and if it hits the target
exactly I return it straight away, because nothing can beat that.

## Complexity
- Time: O(n²) — sorting is O(n log n), then for each of the n
  fixed positions the two pointers scan at most n elements.
- Space: O(1) extra.

## What tripped me up / what I learned
- This is the same skeleton as 3Sum, but the goal changes from
  "find the exact sum" to "track the closest sum", and that one
  change is the whole problem. The `abs(total - target)` comparison
  is the heart of it.
- The early return on an exact match is free speed — once the sum
  equals the target, no other triplet can be closer.
- 353 ms beats 82.15% and 19.02 MB beats 91.14%, which is a solid
  result for an O(n²) two-pointer solution.
