# Linked List Cycle — LeetCode 141 (Easy)

**Pattern:** Linked List + Floyd's tortoise and hare (slow/fast pointers)

## Problem
Given the head of a linked list, return `true` if the list has a cycle
in it — some node can be reached again by following `next` pointers.

## Examples
1. `head = [3, 2, 0, -4]`, tail connects to node index 1 → `true`
2. `head = [1, 2]`, tail connects to node index 0 → `true`
3. `head = [1]`, no cycle → `false`

## Constraints
- `0 <= number of nodes <= 10^4`
- `-10^5 <= Node.val <= 10^5`
- `pos` is `-1` or a valid index (not passed to the function).

## Approach
Two pointers race through the list: `slow` moves 1 step, `fast` moves 2.

- If there's a cycle, fast laps slow inside the loop and they meet.
- If fast reaches `None` (or `fast.next` is `None`), the list ends —
  no cycle.

Beats remembering every visited node in a hash set: same O(n) time,
but O(1) space instead of O(n).

## Complexity
- Time: O(n)
- Space: O(1)

## Result (2026-12-11, user Jadu2049)
Accepted 29/29: **46 ms, beats 98.98%**; **22.61 MB, beats 31.21%**.
