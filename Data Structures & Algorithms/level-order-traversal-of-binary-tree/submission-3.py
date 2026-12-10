# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        
        res = []

        def bfs():
            queue = deque([root])
            while queue:
                n = len(queue)
                curr = []

                for i in range(n):
                    node = queue.popleft()
                    if node.left is not None:
                        queue.append(node.left)
                    if node.right is not None:
                        queue.append(node.right)

                    curr.append(node.val)

                res.append(curr)
                curr = []
                
        bfs()
        return res