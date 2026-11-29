# Product of Array Except Self — notes

Solved 2026-11-29 (LeetCode 238, Medium). Accepted 25/25, 18 ms, 25.44 MB.

## Approach (in your own words)
I do it in two passes with no division. First I walk left to right
and store, at each position, the product of everything to its left.
Then I walk right to left keeping a running product of everything
to the right, and multiply it into the answer I already stored. The
answer at each position ends up as left-product times right-product,
which is exactly the product of everything except itself.

## Complexity
- Time: O(n) — two linear passes.
- Space: O(1) extra, besides the output array itself.

## What tripped me up / what I learned
- Division looks like the easy answer, but it is banned for a
  reason: a single zero in the array breaks it, and two zeros break
  it completely. Building the answer from both sides avoids the
  problem entirely.
- The trick is reusing the output array as storage for the left
  products — that is what keeps the extra space at O(1).
- 18 ms beats 81.78%. The memory number (25.44 MB, beats 56.83%)
  is mostly the output array itself, which every solution has to
  allocate, so it is nothing to chase.
