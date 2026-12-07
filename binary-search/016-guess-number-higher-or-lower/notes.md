# Guess Number Higher or Lower — notes

Solved 2026-12-07 (LeetCode 374, Easy). Accepted 25/25, 42 ms, 19.16 MB.

## Approach (in your own words)
I binary search the range `1` to `n`. Each time I guess the middle and the API tells me which half the pick is in: `-1` means my guess was too high so the pick is below `mid`, `1` means too low so it is above `mid`, and `0` means I found it. I move `lo` or `hi` past `mid` each time and return `mid` as soon as the API says `0`.

## Complexity
- Time: O(log n) — the search range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The API's return values are the whole trick: `-1` means too high (search left), `1` means too low (search right) — I had to read them the right way round.
- It is a plain binary search on the answer range, not on an array — the `guess` API is the comparison.
- The loop is `lo <= hi` like 69 and 875 — tracking a best answer and returning when found, not narrowing to a boundary like 852.
- 42 ms beats 87.66% and 19.16 MB beats 28.63%. The solution is O(log n) time and O(1) space, which is what the problem asks for.
