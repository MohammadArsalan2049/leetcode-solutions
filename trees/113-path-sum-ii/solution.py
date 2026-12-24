class Solution:
    def pathSum(self, root, targetSum):
        res = []
        def dfs(node, remain, path):
            if not node:
                return
            path.append(node.val)
            if not node.left and not node.right and remain == node.val:
                res.append(path[:])
            dfs(node.left, remain - node.val, path)
            dfs(node.right, remain - node.val, path)
            path.pop()
        dfs(root, targetSum, [])
        return res
