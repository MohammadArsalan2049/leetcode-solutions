# Time Based Key-Value Store — LeetCode 981 (Medium)

**Pattern:** Binary Search (Stage 3 of the starter guide)

## Problem
Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the `TimeMap` class:
- `TimeMap()` Initializes the object of the data structure.
- `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.
- `String get(String key, int timestamp)` Returns a value such that `set` was called previously, with `timestamp_prev <= timestamp`. If there are multiple such values, it returns the value associated with the largest `timestamp_prev`. If there are no values, it returns `""`.

## Examples
1. `["TimeMap", "set", "get", "get", "set", "get", "get"]`, `[[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]` → `[null, null, "bar", "bar", null, "bar2", "bar2"]`

## Constraints
- `1 <= key.length, value.length <= 100`
- `key` and `value` consist of lowercase English letters and digits.
- `1 <= timestamp <= 10^7`
- All the timestamps `timestamp` of `set` are strictly increasing.
- At most `2 * 10^5` calls will be made to `set` and `get`.

## Hints (read one at a time — try before reading the next)
1. **Timestamps arrive in order:** every `set` for a key comes with a strictly larger timestamp than the last, so each key's list of pairs is already sorted — no sorting needed.
2. **`get` is a binary search, not a scan:** find the largest timestamp `<=` the one asked for — the classic "rightmost value not greater than target" search.
3. **Keep the best answer seen so far:** when `pairs[mid]` is old enough, remember its value and keep searching right for a newer one; otherwise search left.
