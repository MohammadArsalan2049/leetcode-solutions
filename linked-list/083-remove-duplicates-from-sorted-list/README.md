# Remove Duplicates from Sorted List — LeetCode 83 (Easy)

**Pattern:** Linked List + skip-next rewiring

## Problem
Given the head of a sorted linked list, delete all duplicates so
each element appears only once. Return the list sorted as well.

## Examples
1. `head = [1, 1, 2]` → `[1, 2]`
2. `head = [1, 1, 2, 3, 3]` → `[1, 2, 3]`

## Constraints
- `0 <= number of nodes <= 300`
- `-100 <= Node.val <= 100`
- The list is guaranteed sorted in ascending order.

## Approach
Sorted means duplicates are neighbours. Walk with one pointer:
if `curr.val == curr.next.val`, unlink the next node and stay put
(there might be a third copy). Otherwise step forward.

## Complexity
- Time: O(n) — one pass.
- Space: O(1).

## Result (2026-12-12, user Jadu2049)
Accepted 168/168: **0 ms, beats 100.00%**; **19.18 MB, beats 63.70%**.
