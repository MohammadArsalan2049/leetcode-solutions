"""Palindrome Linked List — LeetCode 234 (Easy).

Find the middle (slow/fast), reverse the second half, then compare
both halves node by node. O(1) extra space.

Run the tests:  python solution.py
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def list_to_linked_list(values):
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def is_palindrome(head):
    # 1. Find the middle
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # 2. Reverse the second half
    prev = None
    curr = slow
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    # 3. Compare both halves
    left = head
    right = prev
    while right:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def isPalindrome(self, head):
        return is_palindrome(head)


if __name__ == "__main__":
    assert is_palindrome(list_to_linked_list([1, 2, 2, 1])) is True
    assert is_palindrome(list_to_linked_list([1, 2])) is False
    assert is_palindrome(list_to_linked_list([1, 2, 3, 2, 1])) is True
    print("All 3 tests passed.")
