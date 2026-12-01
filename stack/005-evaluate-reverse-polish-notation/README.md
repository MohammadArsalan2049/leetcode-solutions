# Evaluate Reverse Polish Notation — LeetCode 150 (Medium)

**Pattern:** Stack (Stage 6 of the starter guide)

## Problem
You are given an array of strings `tokens` that represents an arithmetic expression in Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:
- The valid operators are `+`, `-`, `*`, and `/`.
- Each operand may be an integer or another expression.
- The division between two integers always truncates toward zero.
- There will not be any division by zero.
- The input represents a valid arithmetic expression in reverse polish notation.
- The answer and all the intermediate calculations can be represented in a 32-bit integer.

## Examples
1. `tokens = ["2","1","+","3","*"]` → `9` — ((2 + 1) * 3) = 9
2. `tokens = ["4","13","5","/","+"]` → `6` — (4 + (13 / 5)) = 6
3. `tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]` → `22`

## Constraints
- `1 <= tokens.length <= 10^4`
- `tokens[i]` is either an operator (`+`, `-`, `*`, or `/`) or an integer in the range `[-200, 200]`.

## Hints (read one at a time — try before reading the next)
1. **Why no brackets?** In reverse Polish notation the order of the tokens already decides what happens first. What data structure naturally holds "things waiting for their operator"?
2. **The tool:** a stack. Push numbers; when an operator arrives, its operands are already on top.
3. **The order trap:** the first pop is the right operand and the second pop is the left operand. It only matters for `-` and `/`.
4. **The division trap:** Python's `//` floors toward negative infinity, but this problem truncates toward zero. `int(a / b)` truncates the right way.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Which operand is popped first, and why does it matter?
- How do you tell a number token from an operator token?
