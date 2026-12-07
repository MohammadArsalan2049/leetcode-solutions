# Valid Perfect Square — notes

Solved 2026-12-07 (LeetCode 367, Easy). Accepted 72/72, 0 ms, 18.92 MB.

## Approach (in your own words)
I binary search for the integer whose square is `num`, searching `x` in `1..num`. At each step I compare `mid * mid` with `num`: equal means I found it, smaller means the root (if it exists) is to the right so I move `lo` past `mid`, and bigger means it is to the left so I move `hi` below `mid`. If the loop ends without an exact match, no integer squares to `num`, so the answer is `false`.

## Complexity
- Time: O(log n) — the search range halves every step.
- Space: O(1) — just a few numbers.

## What tripped me up / what I learned
- The trick is searching the root, not the squares — the values of `x` are sorted, so binary search applies even though no array is given.
- Comparing `mid * mid` instead of calling `sqrt` is the whole point of the problem; the constraint is what forces the binary search.
- It is the same boundary-narrowing shape as 69 (Sqrt(x)) — the difference is that here I need an exact match, while 69 settles for the closest value below.
- 0 ms beats 100.00% and 18.92 MB beats 95.99%. The solution is O(log n) time and O(1) space, which is what the problem asks for.
