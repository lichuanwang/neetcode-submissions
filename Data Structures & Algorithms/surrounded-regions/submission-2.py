class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        visited = set()
        def dfsB(r, c):
            if min(r,c) < 0 or r == ROWS or c == COLS or (r, c) in visited or board[r][c] == 'X': return
            visited.add((r,c))
            board[r][c] = 'B'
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
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                if board[r][c] == 'B':
                    board[r][c] = 'O'

        