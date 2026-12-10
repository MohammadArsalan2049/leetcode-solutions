# Split Array Largest Sum — LeetCode 410 (Hard)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given an integer array `nums` and an integer `k`, split `nums` into `k` non-empty subarrays such that the largest sum of any subarray is minimized. Return the minimized largest sum. A subarray is a contiguous part of the array.

## Examples
1. `nums = [7,2,5,10,8]`, `k = 2` → `18` (split as `[7,2,5]` and `[10,8]`, largest sum 18)
2. `nums = [1,2,3,4,5]`, `k = 2` → `9` (split as `[1,2,3]` and `[4,5]`, largest sum 9)

## Constraints
- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 10^6`
- `1 <= k <= min(50, nums.length)`

## Hints (read one at a time — try before reading the next)
1. **You are not searching an index:** the answer is a value — the smallest largest-subarray-sum that still lets you split into `k` pieces. That value lies between `max(nums)` and `sum(nums)`.
2. **The feasibility check is greedy:** for a candidate limit, walk through the array keeping a running sum; start a new subarray whenever adding the next number would cross the limit. Count the subarrays.
3. **Monotonicity is what makes it binary search:** if a limit works, every bigger limit works too; if it fails, every smaller limit fails. So binary search the smallest working limit.
