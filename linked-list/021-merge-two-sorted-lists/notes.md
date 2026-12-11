# Notes — Merge Two Sorted Lists (LeetCode 21)

## The one insight
Both lists are already sorted, so the next node in my answer is always
whichever head is smaller right now. I don't create new nodes — I just
rewire the existing ones in order.

## The dummy head trick (again)
`dummy = ListNode(0)`, build on `curr`, return `dummy.next`. Same as
Add Two Numbers — without it, picking the very first node needs its
own special case. This is THE linked-list construction pattern.

## The finishing line
`curr.next = list1 if list1 else list2` — when one list runs out, the
rest of the other is already sorted and every value in it is bigger
than everything I've attached, so I splice it on whole instead of
looping node by node.

## Mistakes to avoid
- Forgetting to advance the list I just took a node from — infinite loop.
- Returning `dummy` instead of `dummy.next` (extra leading 0).
- Copying values into new nodes — unnecessary, rewiring is O(1) space.
