# Min Stack — LeetCode 155 (Medium)

**Pattern:** Stack (Stage 6 of the starter guide)

## Problem
Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the `MinStack` class:
- `MinStack()` initializes the stack object.
- `void push(int val)` pushes the element `val` onto the stack.
- `void pop()` removes the element on the top of the stack.
- `int top()` gets the top element of the stack.
- `int getMin()` retrieves the minimum element in the stack.

You must implement a solution with O(1) time complexity for each function.

## Examples
1. `["MinStack","push","push","push","getMin","pop","top","getMin"]` with `[[],[-2],[0],[-3],[],[],[],[]]` → `[null,null,null,null,-3,null,0,-2]`

## Constraints
- `-2^31 <= val <= 2^31 - 1`
- Methods `pop`, `top` and `getMin` operations will always be called on non-empty stacks.
- At most `3 * 10^4` calls will be made to `push`, `pop`, `top`, and `getMin`.

## Hints (read one at a time — try before reading the next)
1. **The problem with a plain stack:** the minimum can change on every pop. What extra information would let you know the minimum after a pop, without scanning?
2. **The tool:** a second stack that mirrors the first. What should it store at each level?
3. **The push rule:** push `min(val, current minimum)` on the second stack, so both stacks stay the same height.
4. **The pop rule:** pop both stacks. Then `top()` is the first stack's top and `getMin()` is the second stack's top.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why do both stacks need to stay the same height?
- What happens with duplicate minimums — does your push rule survive them?
