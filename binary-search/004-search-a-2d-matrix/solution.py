"""Search a 2D Matrix — LeetCode 74 (Medium).

The matrix is sorted row by row, and each row starts after the
previous row ends, so the whole matrix is one sorted list when
flattened. Binary search a flat index from 0 to m*n - 1 and map it
back with row = mid // n, col = mid % n. O(log(m*n)) time, O(1)
space.

Run the tests:  python solution.py
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1
        while left <= right:
            mid = (left + right) // 2
            val = matrix[mid // n][mid % n]
            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid - 1
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) is True
    assert s.searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) is False
    assert s.searchMatrix([[1]], 1) is True
    assert s.searchMatrix([[1]], 2) is False
    assert s.searchMatrix([[1, 3]], 3) is True
    print("All 5 tests passed.")
