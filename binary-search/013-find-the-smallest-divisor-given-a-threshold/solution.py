from typing import List

class Solution:
    def smallestDivisor(self, nums: List[int], threshold: int) -> int:
        def ok(d: int) -> bool:
            return sum((n + d - 1) // d for n in nums) <= threshold

        lo, hi = 1, max(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
