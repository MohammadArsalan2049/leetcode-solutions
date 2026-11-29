# Maximum Subarray — LeetCode 53 (Medium)

**Pattern:** Kadane's Algorithm (Array)

## Problem
Given an integer array `nums`, find the subarray with the largest sum, and return its sum.

## Examples
1. `nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]` → `6` (the subarray `[4, -1, 2, 1]` has the largest sum, 6)
2. `nums = [1]` → `1`
3. `nums = [5, 4, -1, 7, 8]` → `23`

## Constraints
- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Hints (read one at a time — try before reading the next)
1. **One pass is enough:** you never need to look back further than the running sum. What single number do you need to carry forward?
2. **The reset:** if the running sum ever goes negative, it is only dragging the next numbers down. What should you do with it?
3. **All negatives:** if every number is negative, the answer is not zero — it is the least negative number. Does your reset handle that?

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- What is the brute-force answer, and its Big O?
- What is the edge case? (A single element — the answer is that element itself.)

## Result (2026-11-29, user Jadu2049)
Accepted: **210/210 test cases; 38 ms, beats 53.02%**; **31.33 MB, beats 43.82%**.
Solved with Kadane's algorithm: one pass, keeping a running sum and the best sum seen, resetting the running sum whenever starting fresh at the current number is better.
