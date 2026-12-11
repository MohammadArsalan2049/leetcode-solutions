"""Merge Two Sorted Lists — LeetCode 21 (Easy).

Dummy head node, then walk both lists attaching the smaller node
each time. When one list ends, attach the rest of the other whole.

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


def merge_two_lists(list1, list2):
    dummy = ListNode(0)
    curr = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next
        curr = curr.next
    curr.next = list1 if list1 else list2  # attach whatever's left
    return dummy.next


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def mergeTwoLists(self, list1, list2):
        return merge_two_lists(list1, list2)


if __name__ == "__main__":
    assert linked_list_to_list(merge_two_lists(
        list_to_linked_list([1, 2, 4]), list_to_linked_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert linked_list_to_list(merge_two_lists(
        list_to_linked_list([]), list_to_linked_list([]))) == []
    assert linked_list_to_list(merge_two_lists(
        list_to_linked_list([]), list_to_linked_list([0]))) == [0]
    print("All 3 tests passed.")
