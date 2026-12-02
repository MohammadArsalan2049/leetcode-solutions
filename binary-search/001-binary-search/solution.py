"""Binary Search — LeetCode 704 (Easy).

Two pointers on a sorted array. Check the middle: if it is the
target, return its index; if it is smaller, the target is on the
right half; if bigger, on the left half. Each step halves the
search space. O(log n) time, O(1) space.

Run the tests:  python solution.py
"""


def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def search(self, nums, target: int) -> int:
        return search(nums, target)


if __name__ == "__main__":
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert search([5], 5) == 0
    assert search([5], 3) == -1
    assert search([], 1) == -1
    print("All 5 tests passed.")
