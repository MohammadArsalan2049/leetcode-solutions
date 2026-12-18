class Codec:
    def serialize(self, root):
        values = []

        def dfs(node):
            if not node:
                values.append('#')
                return
            values.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ','.join(values)

    def deserialize(self, data):
        values = iter(data.split(','))

        def dfs():
            val = next(values)
            if val == '#':
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()
