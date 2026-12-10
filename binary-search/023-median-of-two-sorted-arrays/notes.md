# Median of Two Sorted Arrays — notes

Solved 2026-12-10 (LeetCode 4, Hard). Accepted 2099/2099, 3 ms, 18.98 MB.

## Approach (in your own words)
I binary search a partition instead of merging the arrays. I first swap so I always search the smaller array, then I cut it at `i` and cut the other array at `j = (m+n+1)//2 - i`, so the two left halves together hold half of all elements. The cut is right when everything on the left is `<=` everything on the right — `maxLeft1 <= minRight2` and `maxLeft2 <= minRight1`. I use `-inf` and `+inf` when a cut sits at an array's edge. If `maxLeft1` is too big, the cut in the first array is too far right, so I move it left; otherwise I move it right. Once the cut fits: with an odd total the median is the biggest value on the left, and with an even total it is the average of the biggest left value and the smallest right value.

## Complexity
- Time: O(log(min(m, n))) — binary search over the smaller array only.
- Space: O(1) extra.

## What tripped me up / what I learned
- The swap at the top is not cosmetic: it guarantees the binary search runs on the smaller array, which is what makes the complexity O(log(min(m, n))) instead of O(log(max(m, n))).
- `total_left = (m+n+1)//2` is the trick that makes the odd case fall out for free — the left half gets the extra element, so the median is just the biggest thing on the left.
- This finishes the binary search stage of the guide — 23 problems in it, from plain Binary Search to this one.
- 3 ms beats 59.79% and 18.98 MB beats 99.78%. The solution is judged by correctness and complexity, not the beats percentage.
