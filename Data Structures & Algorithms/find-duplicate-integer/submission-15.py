class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hashst = {}
        for i, num in enumerate(nums):
            try:
                if hashst[num] == 1:
                    return num
            except:
                hashst.update({num : 1})
        return 0