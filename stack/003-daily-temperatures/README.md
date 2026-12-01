# Daily Temperatures — LeetCode 739 (Medium)

**Pattern:** Monotonic stack (Stage 6 of the starter guide)

## Problem
Given an array of integers `temperatures` representing the daily temperatures, return an array `answer` such that `answer[i]` is the number of days you have to wait after the `ith` day to get a warmer temperature. If there is no future day for which this is possible, keep `answer[i] == 0` instead.

## Examples
1. `temperatures = [73,74,75,71,69,72,76,73]` → `[1,1,4,2,1,1,0,0]`
2. `temperatures = [30,40,50,60]` → `[1,1,1,0]`
3. `temperatures = [30,60,90]` → `[1,1,0]`

## Constraints
- `1 <= temperatures.length <= 10^5`
- `30 <= temperatures[i] <= 100`

## Hints (read one at a time — try before reading the next)
1. **The brute force is O(n²):** for each day, scan forward until a warmer day. What would let you skip days you already know are useless?
2. **The tool:** a stack of day-indices. Scan from right to left so every day after today is already decided.
3. **The pop rule:** a day that is colder than (or equal to) today can never be the answer for today or for any earlier day — today is closer and at least as warm. Pop those.
4. **The answer:** after popping, the top of the stack (if any) is the nearest warmer day; the wait is `top - i`.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- What does the stack hold — values or indices? Why indices?
- What is the pop condition, and why `<=` instead of `<`?
