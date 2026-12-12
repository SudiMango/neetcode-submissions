# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def dfs(node):
            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            return 1 + max(left, right)

        def bfs(node):
            if not node:
                return 0

            level = 0
            q = deque([node])
            while q:
                level += 1
                for _ in range(len(q)):
                    curr = q.popleft()

                    if curr.left:
                        q.append(curr.left)
                    if curr.right:
                        q.append(curr.right)

            return level


        return bfs(root)