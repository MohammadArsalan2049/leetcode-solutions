# Sqrt(x) — notes

Solved 2026-12-05 (LeetCode 69, Easy). Accepted 1019/1019, 0 ms, 18.93 MB.

## Approach (in your own words)
I binary search on the answer — the root itself, from 1 to x // 2. For a trial mid I check mid * mid against x: if it equals x that is the answer, if it is smaller then mid is a candidate I remember in ans and I go right, if it is bigger I go left. When the range closes, ans is the biggest integer whose square still fits in x.

## Complexity
- Time: O(log x) — the search range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The ans variable is the trick: for x = 8 there is no exact root, so the last candidate that worked (2) is the answer.
- The loop is `lo <= hi` here, not `lo < hi` like Koko (875) and 1011 — I am tracking the best answer seen so far, not narrowing to a boundary.
- 0 ms beats 100% and 18.93 MB beats 94.81%. The solution is O(log x), which is optimal, and the beats percentage is a noisy percentile, not a grade.
