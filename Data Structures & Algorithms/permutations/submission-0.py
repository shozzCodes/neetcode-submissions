class Solution:
  def permute(self, nums: list[int]) -> list[list[int]]:
        res, sol = [], []
        visited = [False] * len(nums)
        def backt():
            if len(sol) == len(nums):
                res.append(sol.copy())
                return
            for i in range(len(nums)):
                
                if visited[i]:
                    continue

                sol.append(nums[i])
                visited[i] = True
                backt()
                sol.pop()
                visited[i] = False
        backt()
        return res
        