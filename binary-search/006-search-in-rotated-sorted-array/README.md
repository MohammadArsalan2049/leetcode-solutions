# Search in Rotated Sorted Array — LeetCode 33 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
There is an integer array `nums` sorted in ascending order (with **distinct** values).

Prior to being passed to your function, `nums` is **possibly rotated** at an unknown pivot index `k` (`1 <= k < nums.length`) such that the resulting array is `[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]` (0-indexed). For example, `[0,1,2,4,5,6,7]` might be rotated at pivot index `3` and become `[4,5,6,7,0,1,2]`.

Given the array `nums` **after** the possible rotation and an integer `target`, return the index of `target` if it is in `nums`, or `-1` if it is not in `nums`.

You must write an algorithm with `O(log n)` runtime complexity.

## Examples
1. `nums = [4,5,6,7,0,1,2], target = 0` → `4`
2. `nums = [4,5,6,7,0,1,2], target = 3` → `-1`
3. `nums = [1], target = 0` → `-1`

## Constraints
- `1 <= nums.length <= 5000`
- `-10^4 <= nums[i] <= 10^4`
- All values of `nums` are **unique**.
- `nums` is an ascending array that is possibly rotated.
- `-10^4 <= target <= 10^4`

## Hints (read one at a time — try before reading the next)
1. **One half is always sorted:** after a rotation, either the left half or the right half of any middle is sorted. Which one can you tell apart?
2. **The test:** `nums[left] <= nums[mid]` means the left half is sorted. Otherwise the right half is sorted.
3. **Inside the sorted half:** if the left half is sorted and `nums[left] <= target < nums[mid]`, the target is in the left half — search left. Otherwise search right. Mirror the same logic for the right half.
4. **The loop condition:** `left <= right`, like 704 and 74 — you are checking an exact value, not narrowing to a boundary like 278 and 153.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why does `nums[left] <= nums[mid]` prove the left half is sorted — and why `<=` and not `<`?
- Why `left <= right` here, when 153 used `left < right`?
