class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = [[False] * len(grid[0]) for _ in range(len(grid))]
        choices = [
            (0,1),#right
            (0,-1),#left
            (1,0),#down
            (-1,0)#up
        ]
        ans = []
        path = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if visited[i][j] or grid[i][j] == "0":
                    continue
                def backt(dr, dc):
                    if grid[dr][dc] == "0":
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
                backt(i, j)
                ans.append(path.copy())
                path.clear()
        return len(ans)
        