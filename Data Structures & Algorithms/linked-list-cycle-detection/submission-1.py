# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slowStart = head
        fastStart = head

        while fastStart != None:
            slowStart = slowStart.next
            fastStart = fastStart.next
            if fastStart is None:
                return False
            else:
                fastStart = fastStart.next
                
            if fastStart is None:
                return False
            elif slowStart.val == fastStart.val:
                return True

        return False