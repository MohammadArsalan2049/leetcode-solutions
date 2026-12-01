"""Evaluate Reverse Polish Notation — LeetCode 150 (Medium).

One stack, left to right. Numbers are pushed; an operator pops the
top two (first pop is the right operand, second is the left),
applies the operator, and pushes the result back. One number is
left at the end. Division truncates toward zero, so int(a / b) is
used instead of //, which floors. O(n) time, O(n) space.

Run the tests:  python solution.py
"""


def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in "+-*/":
            b = stack.pop()  # right operand
            a = stack.pop()  # left operand
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))  # truncate toward zero
        else:
            stack.append(int(t))
    return stack[0]


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def evalRPN(self, tokens):
        return eval_rpn(tokens)


if __name__ == "__main__":
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    assert eval_rpn(["-7", "2", "/"]) == -3  # truncates toward zero, not -4
    print("All 4 tests passed.")
