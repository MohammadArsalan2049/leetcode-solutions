# Notes — Palindrome Linked List (LeetCode 234)

## The one insight
This problem is just two old problems glued together: middle-finding
(876) plus reversing (206). Once the second half is reversed, the
palindrome check is a simple two-pointer walk.

## Why reverse only half
Reversing the whole list destroys the original order I need to
compare against. Reversing from the middle gives me a second list
that reads backwards — exactly what a palindrome check needs.

## Mistakes to avoid
- Converting to a Python list and comparing with [::-1] — passes,
  but O(n) space and interviewers will push back.
- Comparing while `left` instead of while `right` — for odd lengths
  the reversed half is shorter, so `right` is the safe stop.
