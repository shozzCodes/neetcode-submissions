# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        data = {}
        i = 0
        while head:
            data.update({i : head})
            head = head.next
            i+=1
        n = len(data)
        di = 0
        for i in range(n):
            if i == int(n / 2):
                data[i].next = None 
            elif i % 2 != 0:
                if i < n / 2:
                    data[i].next = data[n-i-1]
                else:
                    data[i].next = data[n-i]
            elif i % 2 == 0:
                if i < n / 2:
                    data[i].next = data[n-i-1]
                else:
                    data[i].next = data[n-i]
