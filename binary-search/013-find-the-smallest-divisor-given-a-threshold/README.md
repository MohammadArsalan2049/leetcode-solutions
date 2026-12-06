# Find the Smallest Divisor Given a Threshold — LeetCode 1283 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given an array of integers `nums` and an integer `threshold`, we will choose a positive integer divisor, divide all the array by it, and sum the division's result. Find the smallest divisor such that the result mentioned above is less than or equal to `threshold`.

Each result of the division is rounded to the nearest integer greater than or equal to that element. (i.e., for the element `7/3`, the result is `3`; for the element `10/2`, the result is `5`.)

## Examples
1. `nums = [1,2,5,9], threshold = 6` → `5`
2. `nums = [2,3,5,7,11], threshold = 11` → `3`

## Constraints
- `1 <= nums.length <= 5 * 10^4`
- `1 <= nums[i] <= 10^6`
- `nums.length <= threshold <= 10^6`

## Hints (read one at a time — try before reading the next)
1. **Binary search on the answer:** the divisor is the thing being searched, just like Koko's speed in 875, the capacity in 1011 and the day in 1482. The array is not sorted — the search range is `1` to `max(nums)`.
2. **The check is the ceil-sum:** for a trial divisor, add up `ceil(nums[i] / divisor)` for every element. Use `(n + d - 1) // d` to get the ceiling with plain integer math, no floats. If the sum is within `threshold`, the divisor works.
3. **Monotonicity:** if a divisor works, every bigger divisor works too — each ceiling only shrinks as the divisor grows. So the working divisors form a suffix of the range, and binary search finds the smallest one.
4. **The loop condition:** `lo < hi`, like 875, 1011 and 1482 — you are narrowing to a boundary (the smallest working divisor), not tracking a best answer like 69.
