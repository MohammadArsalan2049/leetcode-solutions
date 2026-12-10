# Median of Two Sorted Arrays — LeetCode 4 (Hard)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Given two sorted arrays `nums1` and `nums2` of size `m` and `n` respectively, return the median of the two sorted arrays. The overall run time complexity should be O(log (m+n)).

## Examples
1. `nums1 = [1,3]`, `nums2 = [2]` → `2.0`
2. `nums1 = [1,2]`, `nums2 = [3,4]` → `2.5`

## Constraints
- `nums1.length == m`
- `nums2.length == n`
- `0 <= m, n <= 1000`
- `1 <= m + n <= 2000`
- `-10^6 <= nums1[i], nums2[i] <= 10^6`

## Hints (read one at a time — try before reading the next)
1. **Don't merge anything:** merging is O(m+n). The median only needs the middle one or two elements, so find where the merged array would be cut in half.
2. **Binary search a partition, not a value:** cut the smaller array at `i` and the other at `j = (m+n+1)//2 - i`, so the left halves together hold half the elements. The cut is right when everything on the left is `<=` everything on the right.
3. **Edges need sentinels:** when a cut sits at the very start or end of an array, use `-inf` for a missing left value and `+inf` for a missing right value so the comparisons still work.
