from collections import deque

class Solution:
    def zigzagLevelOrder(self, root):
        if not root:
            return []
        q, ans, flip = deque([root]), [], False
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(level[::-1] if flip else level)
            flip = not flip
        return ans
