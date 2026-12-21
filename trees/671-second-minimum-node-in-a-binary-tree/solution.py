class Solution:
    def findSecondMinimumValue(self, root):
        vals = set()

        def dfs(n):
            if n:
                vals.add(n.val)
                dfs(n.left)
                dfs(n.right)

        dfs(root)
        vals.discard(root.val)
        return min(vals) if vals else -1
