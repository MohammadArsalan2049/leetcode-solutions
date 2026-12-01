"""Daily Temperatures — LeetCode 739 (Medium).

Monotonic decreasing stack, scanning right to left. The stack holds
indices whose temperatures are strictly decreasing, so its top is
always the nearest day warmer than the day I am looking at. For each
day I pop every index that is not warmer, then the top of the stack
(if any) is the next warmer day. O(n) time, O(n) space.

Run the tests:  python solution.py
"""


def daily_temperatures(temperatures):
    n = len(temperatures)
    ans = [0] * n
    stack = []  # indices with decreasing temperatures
    for i in range(n - 1, -1, -1):
        while stack and temperatures[stack[-1]] <= temperatures[i]:
            stack.pop()
        if stack:
            ans[i] = stack[-1] - i
        stack.append(i)
    return ans


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def dailyTemperatures(self, temperatures):
        return daily_temperatures(temperatures)


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([90, 80, 70]) == [0, 0, 0]
    assert daily_temperatures([50]) == [0]
    print("All 5 tests passed.")
