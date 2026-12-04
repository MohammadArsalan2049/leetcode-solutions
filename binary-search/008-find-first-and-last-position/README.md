# Find First and Last Position of Element in Sorted Array — LeetCode 34 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given an array of integers `nums` sorted in non-decreasing order, find the starting and ending position of a given `target` value.

If `target` is not found in the array, return `[-1, -1]`.

You must write an algorithm with `O(log n)` runtime complexity.

## Examples
1. `nums = [5,7,7,8,8,10], target = 8` → `[3,4]`
2. `nums = [5,7,7,8,8,10], target = 6` → `[-1,-1]`
3. `nums = [], target = 0` → `[-1,-1]`

## Constraints
- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `nums` is a non-decreasing array.
- `-10^9 <= target <= 10^9`

## Hints (read one at a time — try before reading the next)
1. **One search is not enough:** a plain binary search finds *a* copy of the target, not the first or last one — you need two searches, or one search that keeps narrowing after a hit.
2. **On a hit, do not stop:** record the index, then keep searching — left for the first position, right for the last.
3. **The loop condition:** `left <= right`, like 704 and 33 — you are checking an exact value, not narrowing to a boundary like 153 and 162.
4. **One helper, two calls:** the two searches are the same code except for which side they keep after a hit — write one `bound(first)` helper and call it twice.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why does recording the hit and continuing left give the *first* position?
- Why `left <= right` here, when 153 and 162 used `left < right`?
