class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        product = []
        l = []
        temp = 1
        for i in nums:
            l.append(temp)
            temp *= i

        r = []
        temp = 1
        j = len(nums)-1
        while j >= 0:
            r.append(temp)
            temp *= nums[j]
            j -= 1
        r.reverse()
        for k in range(len(nums)):
            product.append(l[k]*r[k])


        return product