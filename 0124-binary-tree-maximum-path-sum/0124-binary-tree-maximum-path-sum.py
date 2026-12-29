class Solution(object):
    def maxPathSum(self, root):
        self.maxi = float('-inf')
        def dfs(root):
            if root is None:
                return 0
            left = max(0, dfs(root.left))
            right = max(0, dfs(root.right))
            self.maxi = max(self.maxi, root.val + left + right)
            return root.val + max(left, right)
        dfs(root)
        return self.maxi