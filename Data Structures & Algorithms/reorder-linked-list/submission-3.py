# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack1 = []
        stack2 = []
        queue = deque()
        
        # put everything in a stack
        curr = head
        while curr:
            stack1.append(curr)
            curr = curr.next
        
        # take out top half to a queue
        lenToDeque = len(stack1) // 2
        while lenToDeque != 0:
            queue.append(stack1.pop())
            lenToDeque -= 1

        # reverse original stack
        while stack1:
            stack2.append(stack1.pop())

        # rearrange
        dummy = ListNode()
        tail = dummy
        while stack2:
            tail.next = stack2.pop()
            tail = tail.next
            if queue:
                tail.next = queue.popleft()
                tail = tail.next

        tail.next = None
