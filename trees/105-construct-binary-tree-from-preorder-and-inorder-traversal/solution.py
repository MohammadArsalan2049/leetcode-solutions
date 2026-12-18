class Solution:
    def buildTree(self, preorder, inorder):
        index = {val: i for i, val in enumerate(inorder)}
        pre_idx = 0

        def dfs(left, right):
            nonlocal pre_idx
            if left > right:
                return None
            val = preorder[pre_idx]
            pre_idx += 1
            node = TreeNode(val)
            mid = index[val]
            node.left = dfs(left, mid - 1)
            node.right = dfs(mid + 1, right)
            return node

        return dfs(0, len(inorder) - 1)
