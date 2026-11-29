# Maximum Subarray — notes

Solved 2026-11-29 (LeetCode 53, Medium). Accepted 210/210, 38 ms, 31.33 MB.

## Approach (in your own words)
I walk through the array once, keeping a running sum. At each
number I ask one question: is it better to extend the subarray I
already have, or start fresh at this number? I take whichever is
bigger, and I keep track of the best sum I have ever seen. If the
running sum goes negative, starting fresh wins automatically,
because a negative sum only drags the next numbers down. That is
Kadane's algorithm, and it is one pass.

## Complexity
- Time: O(n) — a single pass through the array.
- Space: O(1) extra — just two numbers.

## What tripped me up / what I learned
- The whole problem is one line: `cur = max(x, cur + x)`. The
  reset is not a special case — it falls out of the same comparison.
- The all-negatives case is the one to watch: the answer is the
  least negative number, not zero, and this code handles it because
  `best` starts at `nums[0]` and only ever takes real subarray sums.
- 38 ms beats 53.02% and 31.33 MB beats 43.82%. That is fine — the
  solution is O(n), which is optimal for this problem, and the beats
  percentage is a noisy percentile, not a grade.
