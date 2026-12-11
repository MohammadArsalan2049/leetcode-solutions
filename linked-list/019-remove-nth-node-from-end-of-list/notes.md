# Notes — Remove Nth Node From End of List (LeetCode 19)

## The one insight
I don't need the length of the list. If I keep two pointers a fixed
distance apart, when the front one falls off the end, the back one is
automatically positioned relative to the end — no counting pass needed.

## Why the gap is n+1, not n
Both pointers start at the dummy. I want `slow` to stop one node
*before* the target so I can delete with `slow.next = slow.next.next`.
That extra step of gap is what buys me the "one before" position.
Gap of exactly n would land slow ON the target, and a singly linked
list can't delete the node it's standing on.

## Why the dummy head matters here
If n equals the length, the target is the head itself. With the dummy,
slow just stays at the dummy and the same delete line works. Without
it, removing the head is a special case.

## Mistakes to avoid
- Gap of n instead of n+1 (off by one, lands on the target).
- Starting pointers at head instead of dummy (breaks head removal).
- Two-pass length counting — works, but the gap trick is one pass.
