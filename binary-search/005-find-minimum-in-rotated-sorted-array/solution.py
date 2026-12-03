"""Find Minimum in Rotated Sorted Array — LeetCode 153 (Medium).

The array is two sorted halves stuck together, and the minimum is
the pivot where the second half starts. Binary search, comparing
the middle with the right end: if nums[mid] > nums[right], the
minimum is after mid; otherwise it is at mid or before it. Loop
while left < right — narrowing to one element — and return
nums[left]. O(log n) time, O(1) space.

Run the tests:  python solution.py
"""


class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]


if __name__ == "__main__":
    s = Solution()
    assert s.findMin([3, 4, 5, 1, 2]) == 1
    assert s.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert s.findMin([11, 13, 15, 17]) == 11
    assert s.findMin([2, 1]) == 1
    assert s.findMin([1]) == 1
    print("All 5 tests passed.")
