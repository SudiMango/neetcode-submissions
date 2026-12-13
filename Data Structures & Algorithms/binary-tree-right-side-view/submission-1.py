# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        self.res = []

        def bfs(node):
            if not node:
                return

            q = deque([root])
            while q:
                counter = 0
                qLen = len(q)
                for _ in range(qLen):
                    curr = q.popleft()
                    counter += 1

                    if curr.left:
                        q.append(curr.left)
                    if curr.right:
                        q.append(curr.right)    

                    if counter == qLen:
                        self.res.append(curr.val)

        bfs(root)
        return self.res