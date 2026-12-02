# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None:
            return False
        
        hashst = {}
        while head:
            try:
                if hashst[id(head)]:
                    return True
            except:
                hashst.update({id(head) : True})
            head = head.next
        return False