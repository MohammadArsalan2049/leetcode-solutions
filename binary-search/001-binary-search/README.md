# Binary Search — LeetCode 704 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given an array of integers `nums` which is sorted in ascending order, and an integer `target`, write a function to search `target` in `nums`. If `target` exists, then return its index. Otherwise, return `-1`.

You must write an algorithm with `O(log n)` runtime complexity.

## Examples
1. `nums = [-1,0,3,5,9,12], target = 9` → `4`
2. `nums = [-1,0,3,5,9,12], target = 2` → `-1`

## Constraints
- `1 <= nums.length <= 10^4`
- `-10^4 < nums[i], target < 10^4`
- All the integers in `nums` are unique.
- `nums` is sorted in ascending order.

## Hints (read one at a time — try before reading the next)
1. **The brute force is O(n):** scan from the left. What does the sorted order buy you — how much of the array can one comparison rule out?
2. **The tool:** two pointers, `left` and `right`, and the middle between them.
3. **The loop condition:** keep going while `left <= right`. Why `<=` and not `<`?
4. **The update:** if the middle is smaller than the target, the answer is to the right — `left = mid + 1`. Otherwise `right = mid - 1`.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why does the loop need `left <= right`?
- What does the function return when the target is not there?
