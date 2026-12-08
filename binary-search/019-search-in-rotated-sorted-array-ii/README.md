# Search in Rotated Sorted Array II — LeetCode 81 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
There is an integer array `nums` sorted in non-decreasing order (not necessarily with distinct values). Before being passed to your function, `nums` is rotated at an unknown pivot index `k` (0 <= k < nums.length) such that the resulting array is `[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]` (0-indexed). Given the array `nums` after the rotation and an integer `target`, return `true` if `target` is in `nums`, or `false` if it is not in `nums`. You must decrease the overall operation steps as much as possible.

## Examples
1. `nums = [2,5,6,0,0,1,2], target = 0` → `true`
2. `nums = [2,5,6,0,0,1,2], target = 3` → `false`

## Constraints
- `1 <= nums.length <= 5000`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is guaranteed to be rotated at some pivot.
- `-10^4 <= target <= 10^4`

## Hints (read one at a time — try before reading the next)
1. **It is problem 33 with duplicates:** the same "one half is sorted" idea applies — the only new problem is telling which half is sorted when the ends and the middle are equal.
2. **When `nums[left] == nums[mid] == nums[right]`, shrink both ends:** you cannot tell which half is sorted, so move `left` one step right and `right` one step left and try again.
3. **Duplicates cost you the log guarantee:** in the worst case (all values equal) the search degrades to O(n) — that is why this version returns a boolean instead of an index.
