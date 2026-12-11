# Reverse Linked List — LeetCode 206 (Easy)

**Pattern:** Linked List + three pointers (prev / curr / next)

## Problem
Given the head of a singly linked list, reverse the list and return the
reversed list.

## Examples
1. `head = [1, 2, 3, 4, 5]` → `[5, 4, 3, 2, 1]`
2. `head = [1, 2]` → `[2, 1]`
3. `head = []` → `[]`

## Constraints
- `0 <= number of nodes <= 5000`
- `-5000 <= Node.val <= 5000`

## Approach
Walk the list once, flipping each arrow to point backwards:

- `prev` starts as `None` (the reversed list built so far), `curr` at head.
- Save `curr.next` first — once the arrow flips, the rest of the list
  would be lost without it.
- Point `curr.next` at `prev`, then step both pointers forward.
- When `curr` runs out, `prev` is the new head.

## Complexity
- Time: O(n) — one pass.
- Space: O(1) — just three pointers, no new nodes.

## Result (2026-12-11, user Jadu2049)
Accepted 28/28: **0 ms, beats 100.00%**; **20.34 MB, beats 59.90%**.
