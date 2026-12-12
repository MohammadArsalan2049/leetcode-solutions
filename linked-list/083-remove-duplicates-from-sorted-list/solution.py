"""Remove Duplicates from Sorted List — LeetCode 83 (Easy).

Duplicates are neighbours in a sorted list: if curr and curr.next
match, unlink curr.next and stay; otherwise step forward.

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


def delete_duplicates(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next  # skip duplicate, stay put
        else:
            curr = curr.next
    return head


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def deleteDuplicates(self, head):
        return delete_duplicates(head)


if __name__ == "__main__":
    assert linked_list_to_list(delete_duplicates(list_to_linked_list([1, 1, 2]))) == [1, 2]
    assert linked_list_to_list(delete_duplicates(list_to_linked_list([1, 1, 2, 3, 3]))) == [1, 2, 3]
    assert linked_list_to_list(delete_duplicates(list_to_linked_list([1, 1, 1]))) == [1]
    print("All 3 tests passed.")
