# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        listLen = 0
        curr = head
        while curr:
            curr = curr.next
            listLen += 1

        # cases:
        # listLen is 0 or 1
        # removing the last item of a list
        # removing the first item of a list

        if listLen == 0 or listLen == 1:
            return None

        curr = head
        counter = listLen - n - 1
        while curr:
            if counter == 0:
                curr.next = curr.next.next
                break
            elif counter == -1:
                temp = head
                head = head.next
                temp.next = None
                return head
            else:
                curr = curr.next
                counter -= 1
        
        return head