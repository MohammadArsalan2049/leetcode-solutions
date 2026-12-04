# Find Peak Element — LeetCode 162 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
A peak element is an element that is strictly greater than its neighbors.

Given a 0-indexed integer array `nums`, find a peak element, and return its index. If the array contains multiple peaks, return the index to any of the peaks.

You may imagine that `nums[-1] = nums[n] = -∞`. In other words, an element is always considered to be strictly greater than a neighbor that is outside the array.

You must write an algorithm that runs in `O(log n)` time.

## Examples
1. `nums = [1,2,3,1]` → `2` (3 is a peak, index 2)
2. `nums = [1,2,1,3,5,6,4]` → `1` or `5` (2 is a peak at index 1; 6 is a peak at index 5)

## Constraints
- `1 <= nums.length <= 1000`
- `-2^31 <= nums[i] <= 2^31 - 1`
- `nums[i] != nums[i+1]` for all valid `i`

## Hints (read one at a time — try before reading the next)
1. **Compare mid with its right neighbour, not with a target:** there is no target here — the only comparison that matters is `nums[mid]` vs `nums[mid + 1]`.
2. **One side always has a peak:** if `nums[mid] > nums[mid + 1]`, the left side (including mid) must contain a peak — the values fall as you move right, so they have to rise somewhere on the left. Otherwise the right side must contain one.
3. **The loop condition:** `left < right`, like 153 and 278 — you are narrowing to a boundary (the peak), not checking an exact value like 704 and 33.
4. **Why mid + 1 is safe:** with `left < right`, mid is never the last index, so `nums[mid + 1]` always exists.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why does `nums[mid] > nums[mid + 1]` prove a peak exists on the left?
- Why `left < right` here, when 704 and 33 used `left <= right`?
