# Remove Nth Node From End of List — LeetCode 19 (Medium)

**Pattern:** Linked List + two pointers with a fixed gap (+ dummy head)

## Problem
Given the head of a linked list, remove the nth node from the end of
the list and return its head.

## Examples
1. `head = [1, 2, 3, 4, 5]`, `n = 2` → `[1, 2, 3, 5]`
2. `head = [1]`, `n = 1` → `[]`
3. `head = [1, 2]`, `n = 1` → `[1]`

## Constraints
- `1 <= number of nodes <= 30`
- `0 <= Node.val <= 100`
- `1 <= n <= number of nodes`

## Approach
One pass with two pointers kept n+1 apart:

- Dummy head node first, so removing the actual head is not a special case.
- Move `fast` n+1 steps ahead of `slow` (both start at the dummy).
- Walk them together until `fast` falls off the end — now `slow` sits
  exactly one node before the target.
- Delete with `slow.next = slow.next.next`, return `dummy.next`.

## Complexity
- Time: O(n) — single pass.
- Space: O(1)

## Result (2026-12-11, user Jadu2049)
Accepted 208/208: **0 ms, beats 100.00%**; **19.04 MB, beats 85.79%**.
