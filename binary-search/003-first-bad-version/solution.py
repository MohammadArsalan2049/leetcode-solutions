"""First Bad Version — LeetCode 278 (Easy).

Binary search for a boundary, not an exact value. Check the
middle: if it is bad, the first bad version is at mid or earlier;
if it is good, it is after mid. Loop while left < right — narrowing
to one version — and return left. O(log n) calls to isBadVersion,
O(1) space.

Run the tests:  python solution.py
"""


def first_bad_version(n, is_bad):
    left, right = 1, n
    while left < right:
        mid = (left + right) // 2
        if is_bad(mid):
            right = mid
        else:
            left = mid + 1
    return left


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left


if __name__ == "__main__":
    assert first_bad_version(5, lambda v: v >= 4) == 4
    assert first_bad_version(1, lambda v: v >= 1) == 1
    assert first_bad_version(5, lambda v: v >= 5) == 5
    assert first_bad_version(10, lambda v: v >= 2) == 2
    print("All 4 tests passed.")
