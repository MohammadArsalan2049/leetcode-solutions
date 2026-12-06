# Peak Index in a Mountain Array — LeetCode 852 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
You are given an integer mountain array `arr` of length `n` where the values increase to a peak element and then decrease.

Return the index `i` of the peak element.

Formally: `arr[0] < arr[1] < ... < arr[i-1] < arr[i] > arr[i+1] > ... > arr[n-1]`. You must solve it in `O(log(n))` time.

## Examples
1. `arr = [0,1,0]` → `1`
2. `arr = [0,2,1,0]` → `1`
3. `arr = [0,10,5,2]` → `1`

## Constraints
- `3 <= arr.length <= 10^5`
- `0 <= arr[i] <= 10^6`
- `arr` is guaranteed to be a mountain array.

## Hints (read one at a time — try before reading the next)
1. **The peak is where the slope flips:** compare `arr[mid]` with `arr[mid + 1]` — that one comparison tells you which side of the peak you are on.
2. **Still climbing:** if `arr[mid] < arr[mid + 1]`, you are on the way up, so the peak is to the right — `lo = mid + 1`.
3. **Past the peak:** otherwise you are on the way down (or standing on the peak), so the peak is at `mid` or to the left — `hi = mid`.
4. **The loop condition:** `lo < hi`, the same shape as 162 Find Peak Element — but here the mountain guarantee means there is exactly one peak, so you only ever need to check the right neighbour.
