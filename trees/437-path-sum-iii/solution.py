from collections import defaultdict

class Solution:
    def pathSum(self, root, targetSum):
        prefix = defaultdict(int)
        prefix[0] = 1
        def dfs(node, cur):
            if not node:
                return 0
            cur += node.val
            ans = prefix[cur - targetSum]
            prefix[cur] += 1
            ans += dfs(node.left, cur) + dfs(node.right, cur)
            prefix[cur] -= 1
            return ans
        return dfs(root, 0)
