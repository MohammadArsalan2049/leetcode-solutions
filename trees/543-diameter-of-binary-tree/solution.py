class Solution:
    def diameterOfBinaryTree(self, root):
        self.ans = 0
        def dfs(n):
            if not n: return 0
            l, r = dfs(n.left), dfs(n.right)
            self.ans = max(self.ans, l + r)
            return 1 + max(l, r)
        dfs(root)
        return self.ans
