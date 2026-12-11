# Merge Two Sorted Lists — LeetCode 21 (Easy)

**Pattern:** Linked List + dummy head node

## Problem
Merge two sorted linked lists into one sorted list by splicing the
nodes of the first two lists together. Return the head of the merged list.

## Examples
1. `list1 = [1, 2, 4]`, `list2 = [1, 3, 4]` → `[1, 1, 2, 3, 4, 4]`
2. `list1 = []`, `list2 = []` → `[]`
3. `list1 = []`, `list2 = [0]` → `[0]`

## Constraints
- `0 <= number of nodes in each list <= 50`
- `-100 <= Node.val <= 100`
- Both lists are sorted in non-decreasing order.

## Approach
Build the answer behind a dummy head node so the first node needs no
special case. Walk both lists together, each time attaching the smaller
node and advancing that list. When one list runs out, attach whatever
remains of the other in one step — it's already sorted.

## Complexity
- Time: O(n + m) — every node visited once.
- Space: O(1) — nodes are rewired, not copied.

## Result (2026-12-11, user Jadu2049)
Accepted 208/208: **0 ms, beats 100.00%**; **19.17 MB, beats 67.55%**.
