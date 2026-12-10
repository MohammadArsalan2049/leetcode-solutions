from typing import List


class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def can_split(limit: int) -> bool:
            count = 1
            cur = 0
            for num in nums:
                if cur + num > limit:
                    count += 1
                    cur = num
                else:
                    cur += num
            return count <= k

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_split(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
