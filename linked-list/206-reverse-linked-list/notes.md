# Notes — Reverse Linked List (LeetCode 206)

## The one insight
Reversing a linked list is just flipping every arrow to point at the
previous node. The only danger is losing the rest of the list the moment
I flip an arrow, so I save `curr.next` before touching it.

## The four lines that do everything
```python
nxt = curr.next   # don't lose the rest of the list
curr.next = prev  # flip the arrow
prev = curr       # prev steps forward
curr = nxt        # curr steps forward
```
`prev` starts as `None` because the old head becomes the tail, and the
tail points at nothing. When `curr` runs off the end, `prev` is sitting
on the old tail — that's my new head.

## Mistakes to avoid
- Flipping `curr.next` before saving it — the rest of the list is gone.
- Returning `curr` (it's `None` at the end) instead of `prev`.
- Creating new nodes — not needed, just rewire the existing ones, O(1) space.
