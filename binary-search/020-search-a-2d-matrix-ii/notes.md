# Search a 2D Matrix II — notes

Solved 2026-12-08 (LeetCode 240, Medium). Accepted 130/130, 201 ms, 25.53 MB.

## Approach (in your own words)
I start at the top-right corner of the matrix. That cell is the largest in its row and the smallest in its column, so one comparison tells me where to go: if it equals the target I am done, if it is bigger than the target I move left (everything below in that column is even bigger), and if it is smaller I move down (everything to the left in that row is even smaller). Each step eliminates a whole row or column, so I walk at most m + n steps.

## Complexity
- Time: O(m + n) — at most one step per row and one per column.
- Space: O(1) — just two pointers.

## What tripped me up / what I learned
- This is not problem 74: the matrix is not sorted as one flat list, so flattening binary search does not work here — only rows and columns are sorted.
- The top-right corner is the key: it is the only cell where one comparison eliminates a full row or column.
- 201 ms beats 5.28% and 25.53 MB beats 48.96%. The approach is O(m + n), which is the right complexity for this problem — the beats percentage is noisy and does not change that.
