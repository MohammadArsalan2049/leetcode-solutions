class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        if not root:
            return
        left, right = root.left, root.right
        self.flatten(left)
        self.flatten(right)
        root.left = None
        root.right = left
        cur = root
        while cur.right:
            cur = cur.right
        cur.right = right
