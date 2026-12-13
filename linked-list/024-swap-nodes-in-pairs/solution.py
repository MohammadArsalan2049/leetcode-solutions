class Solution:
    def swapPairs(self, head):
        dummy = ListNode(0, head)
        prev = dummy
        while head and head.next:
            first, second = head, head.next
            prev.next = second
            first.next = second.next
            second.next = first
            prev = first
            head = first.next
        return dummy.next
