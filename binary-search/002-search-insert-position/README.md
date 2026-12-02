# Search Insert Position — LeetCode 35 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

## Examples
1. `nums = [1,3,5,6], target = 5` → `2`
2. `nums = [1,3,5,6], target = 2` → `1`
3. `nums = [1,3,5,6], target = 7` → `4`

## Constraints
- `1 <= nums.length <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` contains distinct values sorted in ascending order.
- `-10^4 <= target <= 10^4`

## Hints (read one at a time — try before reading the next)
1. **Same as Binary Search (704):** the search part is identical. What changes is only what you return when the target is not there.
2. **The question to ask:** when the loop ends, where is `left` pointing? Walk through `[1,3,5,6]` with target 2 on paper.
3. **The answer:** `left` is exactly the insertion index — every element before it is smaller than the target, every element from it on is bigger.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- What does `left` point to when the loop ends?
- Why does returning `left` work for targets smaller than everything and bigger than everything?
