# First Bad Version — LeetCode 278 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
You are a product manager and currently leading a team to develop a new product. Unfortunately, the latest version of your product fails the quality check. Since each version is developed based on the previous version, all the versions after a bad version are also bad.

Suppose you have `n` versions `[1, 2, ..., n]` and you want to find out the first bad one, which causes all the following ones to be bad.

You are given an API `bool isBadVersion(version)` which returns whether `version` is bad. Implement a function to find the first bad version. You should minimize the number of calls to the API.

## Examples
1. `n = 5, bad = 4` → `4`
2. `n = 1, bad = 1` → `1`

## Constraints
- `1 <= bad <= n <= 2^31 - 1`

## Hints (read one at a time — try before reading the next)
1. **Same as Binary Search (704), different question:** you are not looking for an exact value — you are looking for the boundary where good turns bad. What does the middle tell you?
2. **The tool:** two pointers, `left = 1` and `right = n`. Check the middle with `isBadVersion(mid)`.
3. **The loop condition:** `left < right`, not `<=` — you are narrowing to one version, not checking an exact match.
4. **The update:** if mid is bad, the first bad version is at mid or earlier — `right = mid`. If mid is good, it is after mid — `left = mid + 1`.

## Before you code (1-minute checklist from the guide)
- What pattern is this? What are the inputs/outputs?
- Why `left < right` here, when 704 used `left <= right`?
- Why is the update `right = mid` and not `right = mid - 1`?
