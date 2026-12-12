# Notes — Remove Duplicates from Sorted List (LeetCode 83)

## The one insight
"Sorted" is the gift in this problem: duplicates can only ever sit
next to each other, so I never need a set to remember seen values.
Just compare each node with its neighbour.

## Stay put after deleting
```python
if curr.val == curr.next.val:
    curr.next = curr.next.next  # delete, but DON'T move
else:
    curr = curr.next
```
Not moving after a delete is the key detail — [1, 1, 1] needs two
deletes from the same spot. Moving forward too early leaves a copy
behind.

## Mistakes to avoid
- Advancing curr after every delete (breaks triple duplicates).
- Forgetting the empty-list case — `while curr and curr.next`
  handles it naturally.
