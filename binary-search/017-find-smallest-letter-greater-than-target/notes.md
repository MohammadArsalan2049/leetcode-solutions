# Find Smallest Letter Greater Than Target — notes

Solved 2026-12-07 (LeetCode 744, Easy). Accepted 167/167, 0 ms, 20.68 MB.

## Approach (in your own words)
I binary search the sorted letters for the first one strictly greater than `target`. If `letters[mid] <= target`, the answer has to be to the right, so I move `lo` past `mid`; otherwise the answer could be `mid` or to the left, so I move `hi` below `mid`. When the loop ends, `lo` is the first index whose letter is greater than `target` — and if every letter is `<= target`, `lo` is past the end, so `lo % len(letters)` wraps around to `letters[0]`.

## Complexity
- Time: O(log n) — the search range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The comparison has to be `<=`, not `<` — a letter equal to `target` does not count, it has to be strictly greater, so equal letters get skipped the same as smaller ones.
- The wrap-around is the whole edge case: when nothing is greater, the answer is the first letter, and `lo % len(letters)` handles it in one line instead of an extra if.
- It is the same lower-bound shape as 35 and 852 — narrowing to a boundary, not tracking a best answer like 69 and 875.
- 0 ms beats 100.00% and 20.68 MB beats 24.57%. The solution is O(log n) time and O(1) space, which is what the problem asks for.
