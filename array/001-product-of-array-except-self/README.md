# Product of Array Except Self — LeetCode 238 (Medium)

**Pattern:** Prefix / Suffix Products (Array)

## Problem
Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to the product of all the elements of `nums` except `nums[i]`. The product of any prefix or suffix of `nums` is guaranteed to fit in a 32-bit integer. You must write an algorithm that runs in O(n) time and without using the division operation.

## Examples
1. `nums = [1, 2, 3, 4]` → `[24, 12, 8, 6]`
2. `nums = [-1, 1, 0, -3, 3]` → `[0, 0, 9, 0, 0]`

## Constraints
- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- The product of any prefix or suffix of `nums` is guaranteed to fit in a 32-bit integer.

## Hints (read one at a time — try before reading the next)
1. **No division:** the problem bans division for a reason — what breaks if the array contains a zero? So the answer has to be built, not divided out.
2. **Split the product:** the product of everything except `nums[i]` is two pieces multiplied together. What are the two pieces?
3. **Two passes, one array:** you can store the left piece in the answer array on the first pass, then fold the right piece in on the way back. How much extra space does that need?

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- What is the brute-force answer, and its Big O?
- What is the edge case? (A zero in the array — every position except the zero's own gets a zero product.)

## Result (2026-11-29, user Jadu2049)
Accepted: **25/25 test cases; 18 ms, beats 81.78%**; **25.44 MB, beats 56.83%**.
Solved with two passes: left products stored in the answer array, then right products folded in on the way back — O(n) time, O(1) extra space besides the output.
