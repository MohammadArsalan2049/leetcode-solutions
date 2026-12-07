# Valid Perfect Square — LeetCode 367 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given a positive integer `num`, return `true` if `num` is a perfect square or `false` otherwise. You must not use any built-in library function, such as `sqrt`.

## Examples
1. `num = 16` → `true`
2. `num = 14` → `false`

## Constraints
- `1 <= num <= 2^31 - 1`

## Hints (read one at a time — try before reading the next)
1. **The squares are sorted, so binary search them:** you are looking for an integer `x` with `x * x == num` — search `x` in `1..num` instead of building the squares.
2. **Compare `mid * mid` with `num`:** if it is smaller, the answer (if it exists) is to the right; if it is bigger, it is to the left.
3. **No square found means not a perfect square:** if the loop ends without an exact match, no integer squares to `num`, so return `false`.
