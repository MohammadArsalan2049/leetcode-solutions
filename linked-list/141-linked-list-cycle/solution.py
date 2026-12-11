"""Linked List Cycle — LeetCode 141 (Easy).

Floyd's tortoise and hare: slow moves 1 step, fast moves 2.
If there's a cycle, fast laps slow and they meet; if fast runs
off the end, there is no cycle.

Run the tests:  python solution.py
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_with_cycle(values, pos):
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos >= 0 and nodes:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


class Solution:
    """LeetCode entry point — same logic, LeetCode's class shape."""

    def hasCycle(self, head):
        return has_cycle(head)


if __name__ == "__main__":
    assert has_cycle(build_with_cycle([3, 2, 0, -4], 1)) is True
    assert has_cycle(build_with_cycle([1, 2], 0)) is True
    assert has_cycle(build_with_cycle([1], -1)) is False
    assert has_cycle(build_with_cycle([], -1)) is False
    print("All 4 tests passed.")
