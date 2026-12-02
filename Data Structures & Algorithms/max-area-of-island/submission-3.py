class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = [[False] * len(grid[0]) for _ in range(len(grid))]
        choices = [
            (0,1),#right
            (0,-1),#left
            (1,0),#down
            (-1,0)#up
        ]
        res = 0
        ans = []
        path = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if visited[i][j] or grid[i][j] == 0:
                    continue
                def backt(dr, dc):
                    if grid[dr][dc] == 0:
                        return
                    visited[dr][dc] = True
                    path.append(grid[dr][dc])
                    for r, c in choices:
                        row = dr + r
                        col = dc + c
                        if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                            continue
                        if visited[row][col]:
                            continue
                        backt(row, col)
                    # path.pop()
                    # visited[dr][dc] = False
                backt(i, j)
                ans.append(path.copy())
                res = max(res, len(path))
                path.clear()
        return res