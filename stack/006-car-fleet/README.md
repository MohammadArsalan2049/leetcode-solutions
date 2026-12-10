# Car Fleet — LeetCode 853 (Medium)

**Pattern:** Stack (Stage 6 of the starter guide)

## Problem
There are `n` cars at given miles away from the starting mile 0, traveling to reach the mile `target`. You are given two integer arrays `position` and `speed`, both of length `n`, where `position[i]` is the starting mile of the `i`th car and `speed[i]` is the speed of the `i`th car in miles per hour. A car cannot pass another car, but it can catch up to it and drive bumper to bumper at the speed of the slower car. A car fleet is a group of cars driving at the same speed and bumper to bumper. Return the number of car fleets that will arrive at the target.

## Examples
1. `target = 12`, `position = [10,8,0,5,3]`, `speed = [2,4,1,1,3]` → `3`
2. `target = 10`, `position = [3]`, `speed = [3]` → `1`
3. `target = 100`, `position = [0,2,4]`, `speed = [4,2,1]` → `1`

## Constraints
- `n == position.length == speed.length`
- `1 <= n <= 10^5`
- `0 < target <= 10^6`
- `0 <= position[i] < target`
- All the values of `position` are unique.
- `0 < speed[i] <= 10^6`

## Hints (read one at a time — try before reading the next)
1. **Sort by position, closest to the target first:** a car can only ever catch the cars in front of it, never the ones behind.
2. **A fleet is defined by its slowest member:** compute each car's time to the target, `(target - position) / speed`, and keep the slowest time seen so far among the cars ahead.
3. **A new fleet starts only when a car is slower than everything ahead:** if its time is greater than the slowest time so far, it can never catch up — new fleet. Otherwise it merges into the fleet ahead.
