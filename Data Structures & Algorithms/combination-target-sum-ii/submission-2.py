class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        sol = []
        start = 0
        visited = [False] * len(candidates)
        def backt(i, start):
            if sum(sol) > target:
                start = True
                return
            if sum(sol) == target:
                combination = sorted(sol)
                if combination not in res:
                    res.append(combination)

                return
            if i >= len(candidates):
                return
            for i in range(start , len(candidates)):
                if visited[i]:
                    continue
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                sol.append(candidates[i])
                visited[i] = True
                backt(i+1, i+1)
                visited[i] = False
                sol.pop()
            
        backt(0, start)
        return res