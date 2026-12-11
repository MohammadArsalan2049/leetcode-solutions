# Notes — Linked List Cycle (LeetCode 141)

## The one insight
If I race two pointers through the list — one moving 1 step at a time,
the other 2 — a cycle means the fast one eventually laps the slow one
and they land on the same node. No cycle means fast just runs off the
end. No need to remember visited nodes in a set.

## The line doing the most work
`while fast and fast.next:` — fast jumps two nodes at a time, so I have
to check both `fast` and `fast.next` exist before the jump, or it
crashes on lists with an even number of nodes.

## Mistakes to avoid
- Comparing values (`slow.val == fast.val`) instead of identity
  (`slow is fast`) — different nodes can hold the same value.
- Checking `slow is fast` before moving — they start on the same node,
  so that would always say "cycle".
- Using a hash set of visited nodes — works, but O(n) space when O(1)
  is right there.
