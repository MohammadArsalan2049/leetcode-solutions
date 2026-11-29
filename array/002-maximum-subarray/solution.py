"""Maximum Subarray — LeetCode 53 (Medium).

Kadane's algorithm: one pass, keeping a running sum and the best
sum seen. At each number, either extend the current subarray or
start fresh at that number, whichever is bigger. O(n) time, O(1)
extra space.

Run the tests:  python solution.py
"""


def max_sub_array(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def maxSubArray(self, nums):
        return max_sub_array(nums)


if __name__ == "__main__":
    assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_sub_array([1]) == 1
    assert max_sub_array([5, 4, -1, 7, 8]) == 23
    assert max_sub_array([-1, -2, -3]) == -1
    print("All 4 tests passed.")
