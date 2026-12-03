# Find Minimum in Rotated Sorted Array — LeetCode 153 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Suppose an array of length `n` sorted in ascending order is rotated between `1` and `n` times. For example, the array `nums = [0,1,2,4,5,6,7]` might become:
- `[4,5,6,7,0,1,2]` if it was rotated 4 times.
- `[0,1,2,4,5,6,7]` if it was rotated 7 times.

Notice that rotating an array `[a[0], a[1], a[2], ..., a[n-1]]` 1 time results in the array `[a[n-1], a[0], a[1], a[2], ..., a[n-2]]`.

Given the sorted rotated array `nums` of **unique** elements, return the minimum element of this array.

You must write an algorithm that runs in `O(log n)` time.

## Examples
1. `nums = [3,4,5,1,2]` → `1`
2. `nums = [4,5,6,7,0,1,2]` → `0`
3. `nums = [11,13,15,17]` → `11`

## Constraints
- `n == nums.length`
- `1 <= n <= 5000`
- `-5000 <= nums[i] <= 5000`
- All the integers of `nums` are **unique**.
- `nums` is sorted and rotated between `1` and `n` times.

## Hints (read one at a time — try before reading the next)
1. **The minimum is the pivot:** the array is two sorted halves stuck together. The minimum is the only element smaller than the one before it — where the second half starts.
2. **Compare mid with the right end, not with a target:** there is no target here. `nums[mid] > nums[right]` tells you the pivot is to the right of mid.
3. **The update:** if `nums[mid] > nums[right]`, the minimum is after mid — `left = mid + 1`. Otherwise it is at mid or before it — `right = mid`.
4. **The loop condition:** `left < right`, like 278 — you are narrowing to a single element (the boundary), not checking an exact value like 704.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why compare with `nums[right]` and not `nums[left]` — what would go wrong with the left end?
- Why `left < right` here, when 704 and 74 used `left <= right`?
