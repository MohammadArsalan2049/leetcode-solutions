"""Reverse Linked List — LeetCode 206 (Easy).

One pass with three pointers: save curr.next, flip the arrow back
to prev, then step both pointers forward. prev ends as the new head.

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


def linked_list_to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next   # save the rest of the list
        curr.next = prev  # flip the arrow backwards
        prev = curr       # move prev forward
        curr = nxt        # move curr forward
    return prev


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def reverseList(self, head):
        return reverse_list(head)


if __name__ == "__main__":
    assert linked_list_to_list(reverse_list(list_to_linked_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert linked_list_to_list(reverse_list(list_to_linked_list([1, 2]))) == [2, 1]
    assert linked_list_to_list(reverse_list(list_to_linked_list([]))) == []
    print("All 3 tests passed.")
