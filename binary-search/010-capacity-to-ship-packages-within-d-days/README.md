# Capacity To Ship Packages Within D Days — LeetCode 1011 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
A conveyor belt has packages that must be shipped from one port to another within `days` days. The `i`-th package on the conveyor belt has a weight of `weights[i]`. Each day, we load the ship with packages on the conveyor belt (in the order given by `weights`). We may not load more weight than the maximum weight capacity of the ship.

Return the least weight capacity of the ship that will result in all the packages on the conveyor belt being shipped within `days` days.

## Examples
1. `weights = [1,2,3,4,5,6,7,8,9,10], days = 5` → `15`
2. `weights = [3,2,2,4,1,4], days = 3` → `6`
3. `weights = [1,2,3,1,1], days = 4` → `3`

## Constraints
- `1 <= days <= weights.length <= 5 * 10^4`
- `1 <= weights[i] <= 500`

## Hints (read one at a time — try before reading the next)
1. **Binary search on the answer, not the array:** the capacity is the thing being searched, just like Koko's speed in 875. The weights are not sorted by capacity.
2. **The check is the days:** for a trial capacity, walk the weights in order, loading the current day's ship until the next package would overflow — then start a new day. If the days used fit in `days`, the capacity works.
3. **The range:** the lowest possible capacity is the heaviest single package (the ship must at least carry that); the highest is the sum of all weights (everything in one day).
4. **The loop condition:** `left < right`, like 875, 153 and 162 — you are narrowing to a boundary (the minimum working capacity), not checking an exact value like 704 and 33.
