# Min Stack — notes

Solved 2026-12-01 (LeetCode 155, Medium). Accepted 46/46, 265 ms, 30.50 MB.

## Approach (in your own words)
I keep two stacks. The first holds every value I push. The second holds the minimum at each level: when I push a value, I push min(value, current minimum) onto the second stack, so the two stacks always stay the same height. Popping removes the top of both. Then top() is the first stack's top and getMin() is the second stack's top — both O(1), no scanning ever.

## Complexity
- Time: O(1) per operation — push, pop, top and getMin are all single stack operations.
- Space: O(n) — the second stack holds one number per pushed value.

## What tripped me up / what I learned
- The key decision is what the min stack stores: the running minimum at each level, not just the values that were new minimums. Storing the running minimum keeps both stacks the same height, which makes pop trivial — no bookkeeping about when to pop the min stack.
- Duplicate minimums are the case that breaks the "only push when smaller" variant. Pushing the running minimum every time handles them for free.
- 265 ms beats 53.97% and 30.50 MB beats 99.98%. That is fine — every operation is O(1), which is optimal, and the beats percentage is a noisy percentile, not a grade.
