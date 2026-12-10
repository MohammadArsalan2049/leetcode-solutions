# Car Fleet — notes

Solved 2026-12-10 (LeetCode 853, Medium). Accepted 50/50, 144 ms, 41.76 MB.

## Approach (in your own words)
I sort the cars by position in descending order, so I walk from the car closest to the target backwards. For each car I compute its time to the target, `(target - position) / speed`, and I keep the slowest time I have seen so far among the cars ahead. A car starts a new fleet only if its own time is greater than that slowest time — meaning even the slowest car in front reaches the target before it, so it can never catch up. Otherwise it catches the fleet ahead and merges into it. The count of new fleets is the answer.

## Complexity
- Time: O(n log n) — the sort dominates; the scan is O(n).
- Space: O(n) for the sorted list of cars.

## What tripped me up / what I learned
- The "stack" here is really just one running value: the slowest time ahead. A fleet is defined by its slowest member, so I never need to keep the whole fleet — only its time.
- Sorting descending matters: walking from the front means every car I look at can only ever catch cars I have already seen.
- 144 ms beats 87.20% and 41.76 MB beats 40.03%. The solution is judged by correctness and complexity, not the beats percentage.
