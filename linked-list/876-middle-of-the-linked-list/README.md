# Middle of the Linked List — LeetCode 876 (Easy)

**Pattern:** Linked List + slow/fast pointers

## Problem
Given the head of a singly linked list, return the middle node.
If there are two middle nodes, return the second one.

## Examples
1. `head = [1, 2, 3, 4, 5]` → node `3`
2. `head = [1, 2, 3, 4, 5, 6]` → node `4`

## Constraints
- `1 <= number of nodes <= 100`
- `1 <= Node.val <= 100`

## Approach
Two pointers start at head. `slow` moves one step at a time,
`fast` moves two. When `fast` runs out of list, `slow` has covered
exactly half the distance — it's sitting on the middle node.

## Complexity
- Time: O(n) — one pass.
- Space: O(1) — just two pointers.

## Result (2026-12-12, user Jadu2049)
Accepted 36/36: **0 ms, beats 100.00%**; **19.02 MB, beats 83.92%**.
