"""Intersection of Two Linked Lists — LeetCode 160 (Easy).

Each pointer walks its own list, then the other list. Equal total
distance means they meet at the intersection (or both hit None).

Run the tests:  python solution.py
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def get_intersection_node(head_a, head_b):
    a = head_a
    b = head_b
    while a is not b:
        a = a.next if a else head_b
        b = b.next if b else head_a
    return a


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def getIntersectionNode(self, headA, headB):
        return get_intersection_node(headA, headB)


if __name__ == "__main__":
    shared = ListNode(8, ListNode(4, ListNode(5)))
    a = ListNode(4, ListNode(1, shared))
    b = ListNode(5, ListNode(6, ListNode(1, shared)))
    assert get_intersection_node(a, b) is shared
    assert get_intersection_node(ListNode(2, ListNode(6)), ListNode(1, ListNode(5))) is None
    print("All 2 tests passed.")
