# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode])-> Optional[ListNode]:
        nums = []
        while list1 or list2:
            if list1:
                nums.append(list1.val)
                list1 = list1.next
            if list2:
                nums.append(list2.val)
                list2 = list2.next
        nums.sort()
        dummy = ListNode(0)
        ans = dummy
        for i in nums:
            ans.next = ListNode(i)
            ans = ans.next

        return dummy.next