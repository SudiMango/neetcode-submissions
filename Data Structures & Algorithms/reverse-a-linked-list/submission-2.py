# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Recursive
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         if head is None:
#             return None
        
#         if head.next is None:
#             return head

#         def call(prev, curr):
#             if curr.next is None:
#                 curr.next = prev
#                 prev.next = None
#                 return curr

#             newHead = call(curr, curr.next)
#             curr.next = prev
#             prev.next = None
#             return newHead

#         return call(head, head.next)

# Iterative
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        prev = None
        curr = head

        while curr is not None:
            nextNode = curr.next
            curr.next = prev

            prev = curr
            curr = nextNode

        return prev
