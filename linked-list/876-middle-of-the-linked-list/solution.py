"""Middle of the Linked List — LeetCode 876 (Easy).

Slow pointer moves one step, fast moves two. When fast runs out,
slow is on the middle node (the second middle for even lengths).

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


def middle_node(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def middleNode(self, head):
        return middle_node(head)


if __name__ == "__main__":
    assert middle_node(list_to_linked_list([1, 2, 3, 4, 5])).val == 3
    assert middle_node(list_to_linked_list([1, 2, 3, 4, 5, 6])).val == 4
    assert middle_node(list_to_linked_list([1])).val == 1
    print("All 3 tests passed.")
