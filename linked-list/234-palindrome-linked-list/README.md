# Palindrome Linked List — LeetCode 234 (Easy)

**Pattern:** Linked List + slow/fast pointers + reverse second half

## Problem
Given the head of a singly linked list, return true if it is a
palindrome, false otherwise.

## Examples
1. `head = [1, 2, 2, 1]` → `true`
2. `head = [1, 2]` → `false`

## Constraints
- `1 <= number of nodes <= 10^5`
- `0 <= Node.val <= 9`

## Approach
Three steps, all patterns already learned:
1. Find the middle with slow/fast pointers (876).
2. Reverse the second half in place (206).
3. Walk both halves together comparing values.

No converting to a Python list — that would be O(n) extra space.

## Complexity
- Time: O(n) — a few linear passes.
- Space: O(1) — pointers only.

## Result (2026-12-12, user Jadu2049)
Accepted 93/93: **41 ms, beats 47.66%**; **42.78 MB, beats 46.99%**.
