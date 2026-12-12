# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.isSame = False

        def checkTreesEqual(node1, node2):
            if not node1 and not node2:
                return True
            elif not node1 and node2:
                return False
            elif node1 and not node2:
                return False

            q = deque([(node1, node2)])
            while q:
                currNode1, currNode2 = q.popleft()
                if currNode1.val != currNode2.val:
                    return False

                if currNode1.left and currNode2.left:
                    q.append((currNode1.left, currNode2.left))
                elif currNode1.left and not currNode2.left:
                    return False
                elif not currNode1.left and currNode2.left:
                    return False
                if currNode1.right and currNode2.right:
                    q.append((currNode1.right, currNode2.right))
                elif currNode1.right and not currNode2.right:
                    return False
                elif not currNode1.right and currNode2.right:
                    return False
                
            return True

        def dfs(node, subNode):
            if not node and not subNode:
                return True
            elif not node and subNode:
                return False
            elif node and not subNode:
                return False

            if node.val == subNode.val:
                isSame = checkTreesEqual(node, subNode)
                if isSame:
                    self.isSame = isSame

            dfs(node.left, subNode)
            dfs(node.right, subNode)

            return False
                
        dfs(root, subRoot)
        return self.isSame