"""Remove Nth Node From End of List — LeetCode 19 (Medium).

Two pointers with a fixed gap: fast starts n+1 steps ahead of slow,
both from a dummy head. When fast falls off the end, slow is right
before the node to delete.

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


def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = dummy
    fast = dummy
    for _ in range(n + 1):   # open the gap
        fast = fast.next
    while fast:              # walk together till fast falls off
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next  # slow sits just before the target
    return dummy.next


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def removeNthFromEnd(self, head, n):
        return remove_nth_from_end(head, n)


if __name__ == "__main__":
    assert linked_list_to_list(remove_nth_from_end(list_to_linked_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert linked_list_to_list(remove_nth_from_end(list_to_linked_list([1]), 1)) == []
    assert linked_list_to_list(remove_nth_from_end(list_to_linked_list([1, 2]), 1)) == [1]
    assert linked_list_to_list(remove_nth_from_end(list_to_linked_list([1, 2]), 2)) == [2]
    print("All 4 tests passed.")
