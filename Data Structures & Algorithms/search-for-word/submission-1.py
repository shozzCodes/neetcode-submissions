class Solution:
    def find(self, ch, grid):
        ans = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == ch:
                    ans.append([i,j])
        return ans

    def exist(self, board: List[List[str]], word: str) -> bool:
        pos = self.find(word[0], board)
        choices = [
            (0,1),
            (0,-1),
            (1,0),
            (-1,0)
        ]
        string:str = []
        path = []
        visited = [[False] * len(board[0]) for _ in range(len(board))]
        for i , j in enumerate(pos):
            #j[0] -> row and j[1] -> col
            def backt(dr,dc, index):
                visited[dr][dc] = True
                path.append(board[dr][dc])
                if board[dr][dc] != word[index]:
                    return
                if index == len(word) - 1:
                    string.append(path.copy())
                    path.pop()
                    visited[dr][dc] = False
                    return
                for r , c in choices:
                    row = dr + r
                    col = dc + c
                    if not (0 <= row < len(board) and 0 <= col < len(board[0])):
                        continue
                    if board[row][col] != word[index+1]:
                        continue
                    if visited[row][col]:
                        continue
                    backt(row, col, index+1)

                path.pop()
                visited[dr][dc] = False
            backt(j[0], j[1], 0)

        
        temp = "".join(string[0]) if string else ""  
        if word == temp:
            return True

        return False