"""Search Insert Position — LeetCode 35 (Easy).

Binary search, same as 704. If the target is found, return its
index; if the loop ends without finding it, left is sitting exactly
where the target belongs — every element before it is smaller, every
element from it on is bigger. O(log n) time, O(1) space.

Run the tests:  python solution.py
"""


def search_insert(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def searchInsert(self, nums, target: int) -> int:
        return search_insert(nums, target)


if __name__ == "__main__":
    assert search_insert([1, 3, 5, 6], 5) == 2
    assert search_insert([1, 3, 5, 6], 2) == 1
    assert search_insert([1, 3, 5, 6], 7) == 4
    assert search_insert([1, 3, 5, 6], 0) == 0
    assert search_insert([1], 0) == 0
    print("All 5 tests passed.")
