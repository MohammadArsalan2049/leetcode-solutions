# Notes — Middle of the Linked List (LeetCode 876)

## The one insight
I don't need the length first. If one pointer moves twice as fast as
the other, then when the fast one finishes, the slow one is exactly
halfway. Same trick as cycle detection, different job.

## The loop
```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
return slow
```
The condition `fast and fast.next` is what makes even-length lists
return the *second* middle — fast stops one step later, so slow
lands one node further.

## Mistakes to avoid
- Checking only `fast.next` — crashes on odd lengths when fast is None.
- Counting the length and walking again — works, but two passes for
  no reason.
