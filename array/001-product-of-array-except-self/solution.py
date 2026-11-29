"""Product of Array Except Self — LeetCode 238 (Medium).

Two passes, no division: first store the product of everything to
the left of each position, then fold in the product of everything
to the right on the way back. O(n) time, O(1) extra space besides
the output array.

Run the tests:  python solution.py
"""


def product_except_self(nums):
    n = len(nums)
    answer = [1] * n
    left = 1
    for i in range(n):
        answer[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def productExceptSelf(self, nums):
        return product_except_self(nums)


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert product_except_self([2, 3]) == [3, 2]
    assert product_except_self([0, 0]) == [0, 0]
    print("All 4 tests passed.")
