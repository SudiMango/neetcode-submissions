# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        self.lower = None
        self.higher = None
        if p.val < q.val:
            self.lower = p
            self.higher = q
        else:
            self.lower = q
            self.higher = p
        
        self.res = None
        def dfs(node):
            if not node:
                return
                
            if self.lower.val < node.val and self.higher.val > node.val:
                self.res = node
                return
            elif self.lower.val == node.val or self.higher.val == node.val:
                self.res = node
                return
            elif self.lower.val < node.val and self.higher.val < node.val:
                return dfs(node.left)
            elif self.lower.val > node.val and self.higher.val > node.val:
                return dfs(node.right)

            return

        dfs(root)
        return self.res