class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        product = []
        l = []
        r = []
        templ = 1
        tempr = 1
        for i in range(0,len(nums)):
            j = i + 1
            l.append(templ)
            r.append(tempr)
            templ *= nums[i]
            tempr *= nums[-j]
        r.reverse()
        for k in range(len(nums)):
            product.append(l[k]*r[k])


        return product