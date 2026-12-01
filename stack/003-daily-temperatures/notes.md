# Daily Temperatures — notes

Solved 2026-12-01 (LeetCode 739, Medium). Accepted 48/48, 101 ms, 27.82 MB.

## Approach (in your own words)
I scan the temperatures from right to left, keeping a stack of day-indices whose temperatures are strictly decreasing. For each day I pop every index that is not warmer than today — those days can never be the answer for today or for any earlier day, because today is closer and at least as warm. If anything is left on the stack, its top is the nearest warmer day, so the wait is top minus today. Otherwise the answer is 0. Then I push today onto the stack.

## Complexity
- Time: O(n) — each day is pushed and popped at most once.
- Space: O(n) — the stack in the worst case (strictly decreasing temperatures).

## What tripped me up / what I learned
- The pop condition is `<=`, not `<`. Equal temperatures are not warmer, so they have to go — using `<` would give a wrong wait for equal days.
- Scanning right to left is the whole trick: when I stand on a day, every day after it has already been decided, so the stack always holds exactly the candidates that matter.
- 101 ms beats 49.74% and 27.82 MB beats 96.24%. That is fine — the solution is O(n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
