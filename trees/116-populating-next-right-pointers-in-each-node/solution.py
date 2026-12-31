class Solution:
    def connect(self, root):
        cur=root
        while cur and cur.left:
            nxt=cur
            while nxt:
                nxt.left.next=nxt.right
                if nxt.next: nxt.right.next=nxt.next.left
                nxt=nxt.next
            cur=cur.left
        return root
