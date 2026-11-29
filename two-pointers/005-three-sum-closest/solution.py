"""3Sum Closest — LeetCode 16 (Medium).

Sort first, then fix one number and use two pointers on the rest to
find the pair whose sum with the fixed number is closest to the
target. Track the closest sum by absolute difference, and return
immediately on an exact match. O(n^2) time, O(1) extra space.

Run the tests:  python solution.py
"""


def three_sum_closest(nums, target):
    nums.sort()
    closest = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if abs(total - target) < abs(closest - target):
                closest = total
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return total
    return closest


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def threeSumClosest(self, nums, target):
        return three_sum_closest(nums, target)


if __name__ == "__main__":
    assert three_sum_closest([-1, 2, 1, -4], 1) == 2
    assert three_sum_closest([0, 0, 0], 1) == 0
    assert three_sum_closest([1, 1, 1, 0], -100) == 2
    assert three_sum_closest([0, 2, 1, -3], 1) == 0
    print("All 4 tests passed.")
