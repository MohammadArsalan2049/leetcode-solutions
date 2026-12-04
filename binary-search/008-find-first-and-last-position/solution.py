from typing import List

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def bound(first):
            lo, hi = 0, len(nums) - 1
            ans = -1
            while lo <= hi:
                mid = (lo + hi) // 2
                if nums[mid] == target:
                    ans = mid
                    if first:
                        hi = mid - 1
                    else:
                        lo = mid + 1
                elif nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid - 1
            return ans
        return [bound(True), bound(False)]
