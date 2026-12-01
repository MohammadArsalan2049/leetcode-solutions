# Evaluate Reverse Polish Notation — notes

Solved 2026-12-01 (LeetCode 150, Medium). Accepted 24/24, 2 ms, 20.27 MB.

## Approach (in your own words)
I walk through the tokens once with a single stack. Numbers get pushed as ints. When I see an operator, I pop the top two — the first pop is the right operand and the second is the left — apply the operator and push the result back. When the tokens run out, one number is left on the stack and that is the answer.

## Complexity
- Time: O(n) — one pass through the tokens, each pushed and popped once.
- Space: O(n) — the stack in the worst case.

## What tripped me up / what I learned
- The operand order is the whole problem: for `-` and `/` the first pop is the right operand. Getting them backwards still passes `+` and `*` tests, so the bug hides until a subtraction or division shows up.
- Python's `//` floors toward negative infinity, but this problem truncates toward zero — `-7 // 2` is -4, the answer is -3. `int(a / b)` truncates the right way.
- 2 ms beats 59.94% and 20.27 MB beats 96.96%. That is fine — the solution is O(n), which is optimal, and the beats percentage is a noisy percentile, not a grade.
