# Intersection of Two Linked Lists — LeetCode 160 (Easy)

**Pattern:** Linked List + two pointers swapping heads

## Problem
Given the heads of two singly linked lists, return the node where
they intersect. If they never intersect, return null.

## Examples
1. A = [4, 1, 8, 4, 5], B = [5, 6, 1, 8, 4, 5] → node `8`
2. A = [2, 6, 4], B = [1, 5] → `null`

## Constraints
- `1 <= number of nodes <= 3 * 10^4`
- `1 <= Node.val <= 10^5`

## Approach
Pointer `a` walks list A, then jumps to head B. Pointer `b` walks
list B, then jumps to head A. Both travel `lenA + lenB` total, so
the length difference cancels out and they meet exactly at the
intersection — or both reach None at the same time if there is none.

## Complexity
- Time: O(m + n).
- Space: O(1).

## Result (2026-12-12, user Jadu2049)
Accepted 41/41: **108 ms, beats 91.40%**; **37.91 MB, beats 65.94%**.
