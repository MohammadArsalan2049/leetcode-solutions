# Koko Eating Bananas — LeetCode 875 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Koko loves to eat bananas. There are `n` piles of bananas, the `i`-th pile has `piles[i]` bananas. The guards have gone and will come back in `h` hours.

Koko can decide her bananas-per-hour eating speed of `k`. Each hour, she chooses some pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the minimum integer `k` such that she can eat all the bananas within `h` hours.

## Examples
1. `piles = [3,6,7,11], h = 8` → `4`
2. `piles = [30,11,23,4,20], h = 5` → `30`
3. `piles = [30,11,23,4,20], h = 6` → `23`

## Constraints
- `1 <= piles.length <= 10^4`
- `piles.length <= h <= 10^9`
- `1 <= piles[i] <= 10^9`

## Hints (read one at a time — try before reading the next)
1. **Binary search on the answer, not the array:** the speed `k` is the thing being searched — it ranges from 1 to the biggest pile. The array is not sorted by speed.
2. **The check is the hours:** for a trial speed `k`, the hours needed are the sum of `ceil(p / k)` over all piles. If that fits in `h`, the speed works.
3. **Ceil without floats:** `(p + k - 1) // k` is the integer ceil of `p / k` — no floating point needed.
4. **The loop condition:** `left < right`, like 153 and 162 — you are narrowing to a boundary (the minimum working speed), not checking an exact value like 704 and 33.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why is the answer range 1 to `max(piles)` — what do the two ends mean?
- Why `left < right` here, when 704 and 33 used `left <= right`?
