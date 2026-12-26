class Solution:
    def findTilt(self, root):
        self.tilt = 0
        def dfs(node):
            if not node: return 0
            l, r = dfs(node.left), dfs(node.right)
            self.tilt += abs(l - r)
            return node.val + l + r
        dfs(root)
        return self.tilt
