# Minimum Number of Days to Make m Bouquets — LeetCode 1482 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
You are given an integer array `bloomDay`, an integer `m` and an integer `k`. You want to make `m` bouquets. To make a bouquet, you need to use `k` adjacent flowers from the garden.

The garden consists of `n` flowers, the `i`-th flower will bloom in `bloomDay[i]` days and then can be used in exactly one bouquet.

Return the minimum number of days you need to wait to be able to make `m` bouquets from the garden. If it is impossible to make `m` bouquets return `-1`.

## Examples
1. `bloomDay = [1,10,3,10,2], m = 3, k = 1` → `3`
2. `bloomDay = [1,10,3,10,2], m = 3, k = 2` → `-1`
3. `bloomDay = [7,7,7,7,12,7,7], m = 2, k = 3` → `12`

## Constraints
- `bloomDay.length == n`
- `1 <= n <= 10^5`
- `1 <= bloomDay[i] <= 10^9`
- `1 <= m <= 10^6`
- `1 <= k <= n`

## Hints (read one at a time — try before reading the next)
1. **Binary search on the answer:** the day is the thing being searched, just like Koko's speed in 875 and the capacity in 1011. The garden is not sorted by day.
2. **The check is the bouquets:** for a trial day, walk the garden counting consecutive flowers that have bloomed by that day (`bloomDay[i] <= day`). Every time the count hits `k`, that is one bouquet — reset the count and keep going. If you reach `m` bouquets, the day works.
3. **Impossible first:** if `m * k > n` there are not enough flowers in total — return `-1` before searching.
4. **The loop condition:** `lo < hi`, like 875 and 1011 — you are narrowing to a boundary (the earliest day that works), not checking an exact value like 704 and 33.
