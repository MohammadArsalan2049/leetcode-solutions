# Single Element in a Sorted Array — LeetCode 540 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
You are given a sorted array consisting of only integers where every element appears exactly twice, except for one element which appears exactly once.

Return the single element that appears only once.

Your solution must run in `O(log n)` time and `O(1)` space.

## Examples
1. `nums = [1,1,2,3,3,4,4,8,8]` → `4`
2. `nums = [3,3,7,7,10,11,11]` → `10`

## Constraints
- `1 <= nums.length <= 10^5`
- `0 <= nums[i] <= 10^5`
- `nums.length` is odd.

## Hints (read one at a time — try before reading the next)
1. **Pairs have a parity pattern:** before the single element, pairs start at even indices (0–1, 2–3, ...). After the single element, everything shifts by one, so pairs start at odd indices. That shift is what binary search detects.
2. **Force `mid` to be even:** if `mid` is odd, subtract 1 — then `mid` is always the first element of a pair, and you can compare it with `nums[mid + 1]`.
3. **Pair intact:** if `nums[mid] == nums[mid + 1]`, the pair is whole, so the single element is to the right — `lo = mid + 2`.
4. **Pair broken:** otherwise the pair is split by the single element, so it sits at `mid` or to the left — `hi = mid`.
5. **The loop condition:** `lo < hi`, like 852 and 162 — you are narrowing to a boundary (the single element's index), not tracking a best answer like 69.
