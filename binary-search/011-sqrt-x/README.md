# Sqrt(x) — LeetCode 69 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given a non-negative integer `x`, return the square root of `x` rounded down to the nearest integer. The returned integer should be non-negative as well.

You must not use any built-in exponent function or operator.

## Examples
1. `x = 4` → `2`
2. `x = 8` → `2` (the square root of 8 is 2.82842..., rounded down to 2)

## Constraints
- `0 <= x <= 2^31 - 1`

## Hints (read one at a time — try before reading the next)
1. **Binary search on the answer:** the root itself is the thing being searched, from 1 to `x`. The check is `mid * mid` against `x`.
2. **No exact root?** For `x = 8` no integer squares to exactly 8 — remember the last `mid` whose square was still `<= x` in an `ans` variable, and return that.
3. **The range:** for `x >= 2` the root is never bigger than `x // 2`, so `hi = x // 2` is enough (or just use `x`).
4. **The loop condition:** `lo <= hi` here, not `lo < hi` like 875 and 1011 — you are tracking the best answer seen so far, not narrowing to a boundary.
