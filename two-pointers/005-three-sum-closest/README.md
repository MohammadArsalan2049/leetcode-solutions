# 3Sum Closest — LeetCode 16 (Medium)

**Pattern:** Two Pointers (Stage 2 of the starter guide)

## Problem
Given an integer array `nums` of length `n` and an integer `target`, find three integers in `nums` such that the sum is closest to `target`. Return the sum of the three integers. You may assume that each input would have exactly one solution.

## Examples
1. `nums = [-1, 2, 1, -4], target = 1` → `2` (the sum that is closest to the target is `2`, from `-1 + 2 + 1 = 2`)
2. `nums = [0, 0, 0], target = 1` → `0`

## Constraints
- `3 <= nums.length <= 1000`
- `-1000 <= nums[i] <= 1000`
- `-10^4 <= target <= 10^4`

## Hints (read one at a time — try before reading the next)
1. **The sort first:** same opening as 3Sum — sorting makes the two-pointer scan possible. What does sorted order give you here?
2. **Reduce it:** fix one number, then the rest is a Two Sum problem — but this time there is no exact value to hit. What do you track instead of a match?
3. **The early exit:** if the three numbers add up to exactly the target, can anything beat that? What should you do right there?

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- What is the brute-force answer, and its Big O?
- What is the edge case? (All zeros with target 1 — the answer is `0`, the only sum there is.)

## Result (2026-11-29, user Jadu2049)
Accepted: **110/110 test cases; 353 ms, beats 82.15%**; **19.02 MB, beats 91.14%**.
Solved by sorting, fixing one number at a time, and using two pointers on the rest while tracking the sum closest to the target by absolute difference.
