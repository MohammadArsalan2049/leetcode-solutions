"""Min Stack — LeetCode 155 (Medium).

Two stacks: one holds all the values, the other holds the minimum
at each level. On push, the min stack gets min(val, current min),
so both stacks stay the same height; on pop, both are popped. Then
top() and getMin() are just the two stack tops. O(1) per operation,
O(n) space.

Run the tests:  python solution.py
"""


class MinStack:

    def __init__(self):
        self.stack = []      # all values
        self.min_stack = []  # minimum at each level

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        else:
            self.min_stack.append(self.min_stack[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    m = MinStack()
    m.push(-2)
    m.push(0)
    m.push(-3)
    assert m.getMin() == -3
    m.pop()
    assert m.top() == 0
    assert m.getMin() == -2
    # duplicate minimums survive a pop
    m2 = MinStack()
    m2.push(2)
    m2.push(2)
    assert m2.getMin() == 2
    m2.pop()
    assert m2.getMin() == 2
    assert m2.top() == 2
    print("All tests passed.")
