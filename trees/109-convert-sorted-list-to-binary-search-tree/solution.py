class Solution:
    def sortedListToBST(self, head):
        vals=[]
        while head: vals.append(head.val); head=head.next
        def build(l,r):
            if l>r: return None
            m=(l+r)//2
            return TreeNode(vals[m],build(l,m-1),build(m+1,r))
        return build(0,len(vals)-1)
