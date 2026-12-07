# Guess Number Higher or Lower — LeetCode 374 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
We are playing the Guess Game. The game is as follows:

I pick a number from `1` to `n`. You have to guess which number I picked.

Every time you guess wrong, I will tell you whether the number I picked is higher or lower than your guess.

You call a pre-defined API `int guess(int num)`, which returns three possible results:

- `-1`: Your guess is higher than the number I picked (i.e. `num > pick`).
- `1`: Your guess is lower than the number I picked (i.e. `num < pick`).
- `0`: Your guess is equal to the number I picked (i.e. `num == pick`).

Return the number that I picked.

## Examples
1. `n = 10, pick = 6` → `6`
2. `n = 1, pick = 1` → `1`
3. `n = 2, pick = 1` → `1`

## Constraints
- `1 <= n <= 2^31 - 1`
- `1 <= pick <= n`

## Hints (read one at a time — try before reading the next)
1. **The API is the comparison:** `guess(mid)` tells you which half the pick is in, so you can halve the range every step — plain binary search, just with the API instead of an array.
2. **Read the return values the right way round:** `-1` means your guess was too high, so the pick is below `mid`; `1` means too low, so it is above `mid`.
3. **Standard bounds:** `lo = 1`, `hi = n`, loop while `lo <= hi` — you are tracking a best answer, like 69 and 875, not narrowing to a boundary like 852.
4. **Return as soon as you find it:** when `guess` returns `0`, return `mid` straight away.
