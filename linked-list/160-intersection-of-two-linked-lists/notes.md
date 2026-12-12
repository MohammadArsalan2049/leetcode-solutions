# Notes — Intersection of Two Linked Lists (LeetCode 160)

## The one insight
The lists have different lengths before the merge point, so starting
both pointers together never lines them up. But if each pointer
walks *both* lists, they cover the same total distance — and the
only place they can be at the same time is the intersection.

## The swap
```python
while a is not b:
    a = a.next if a else headB   # finished A? start B
    b = b.next if b else headA   # finished B? start A
```
If there's no intersection, both become None on the same step and
the loop exits returning None. No special case needed.

## Mistakes to avoid
- Comparing values (`a.val == b.val`) — different nodes can hold the
  same value. Identity (`is`) is the whole point.
- Using a set of visited nodes — works, but O(n) space when O(1)
  is right there.
