# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        self.res = -1
        
        def dfs(node):
            if not node:
                return

            dfs(node.left)

            if self.k == 1 and self.res == -1:
                self.res = node.val
            else:
                self.k -= 1
            
            dfs(node.right)

        dfs(root)
        return self.res