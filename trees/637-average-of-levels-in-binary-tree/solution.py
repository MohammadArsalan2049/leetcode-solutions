class Solution:
    def averageOfLevels(self, root):
        res, q = [], [root]
        while q:
            nxt, total = [], 0
            for node in q:
                total += node.val
                if node.left: nxt.append(node.left)
                if node.right: nxt.append(node.right)
            res.append(total / len(q))
            q = nxt
        return res
