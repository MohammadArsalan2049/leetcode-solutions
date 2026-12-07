# Find Smallest Letter Greater Than Target — LeetCode 744 (Easy)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
You are given an array of characters `letters` that is sorted in non-decreasing order and a character `target`. There are at least two different characters in `letters`.

Return the smallest character in `letters` that is strictly greater than `target`. If such a character does not exist, return the first character in `letters`.

## Examples
1. `letters = ["c","f","j"], target = "a"` → `"c"`
2. `letters = ["c","f","j"], target = "c"` → `"f"`
3. `letters = ["c","f","j"], target = "d"` → `"f"`

## Constraints
- `2 <= letters.length <= 10^4`
- `letters[i]` is a lowercase English letter.
- `target` is a lowercase English letter.

## Hints (read one at a time — try before reading the next)
1. **The array is sorted, so binary search it:** you are looking for the first letter strictly greater than `target` — the lower bound of `target + 1`.
2. **`<=` is the key comparison:** when `letters[mid] <= target`, the answer must be to the right of `mid` — a letter equal to `target` does not count, it has to be strictly greater.
3. **Wrap-around:** if every letter is `<= target`, there is no greater letter and the answer is `letters[0]` — that is what `lo % len(letters)` handles.
