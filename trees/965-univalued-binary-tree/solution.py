class Solution:
    def isUnivalTree(self, root):
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                continue
            if node.val != root.val:
                return False
            stack.append(node.left)
            stack.append(node.right)
        return True
