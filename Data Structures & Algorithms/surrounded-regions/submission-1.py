class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        borders = set()
        visited = set()
        def dfs(r, c):
            if min(r,c) == 0 or r == ROWS - 1 or c == COLS - 1 or (r, c) in visited or (r,c) in borders or board[r][c] == 'X': return
            board[r][c] = 'X'
            visited.add((r, c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        def dfsB(r, c):
            if min(r,c) < 0 or r == ROWS or c == COLS or (r, c) in visited or board[r][c] == 'X': return
            visited.add((r,c))
            borders.add((r,c))
            dfsB(r + 1, c)
            dfsB(r - 1, c)
            dfsB(r, c + 1)
            dfsB(r, c - 1)
        for c in range(COLS):
            dfsB(0, c)
            dfsB(ROWS - 1, c)

        for r in range(ROWS):
            dfsB(r, 0)
            dfsB(r, COLS - 1)
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c)

        