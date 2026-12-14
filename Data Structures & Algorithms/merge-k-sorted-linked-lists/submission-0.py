# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        minHeap = []
        for i, v in enumerate(lists):
            if v is not None:
                minHeap.append((v.val, i, v))
        heapq.heapify(minHeap)

        while len(minHeap) > 0:
            val, i, minimumNode = heapq.heappop(minHeap)
            tail.next = minimumNode
            tail = tail.next
            
            if minimumNode.next:
                heapq.heappush(minHeap, (minimumNode.next.val, i, minimumNode.next))

        return dummy.next


        