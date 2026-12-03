"""Search in Rotated Sorted Array — LeetCode 33 (Medium).

After a rotation, one half of any middle is always sorted. Check
which half: if nums[left] <= nums[mid], the left half is sorted —
if the target sits inside it, search left, else search right.
Mirror the same logic for the right half. O(log n) time, O(1)
space.

Run the tests:  python solution.py
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert s.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert s.search([1], 0) == -1
    assert s.search([1], 1) == 0
    assert s.search([3, 1], 1) == 1
    print("All 5 tests passed.")
