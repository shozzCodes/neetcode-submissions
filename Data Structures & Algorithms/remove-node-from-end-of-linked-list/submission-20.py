# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head.next == None: return None
        cont = []
        while head:
            cont.append(head)
            head = head.next

        pos = len(cont) - n
        if pos == 0:
            return cont[1]
        
        cont[pos - 1].next = cont[pos].next

        return cont[0]
        