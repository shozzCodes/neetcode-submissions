# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
   def addTwoNumbers(self, list1: Optional[ListNode], list2: Optional[ListNode], carry=0)-> Optional[ListNode]:
        if list1 is None and list2 is None:
            if carry:
                return ListNode(carry)
            return None
        try:
            x = list1.val
        except:
            x = 0
        try:
            y = list2.val
        except:
            y = 0
        digit_sum = x + y + carry

        digit = digit_sum % 10
        carry = digit_sum // 10
        ans = ListNode(digit)
        ans.next = self.addTwoNumbers(list1.next if list1 else None,
                                      list2.next if list2 else None,
                                      carry)
        return ans