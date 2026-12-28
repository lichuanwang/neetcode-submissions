class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        res = []
        pac, atl = set(), set()
        def dfs(r, c, prev, visited):
            if min(r, c) < 0 or r == ROWS or c == COLS or (r,c) in visited or heights[r][c] < prev: return
            visited.add((r,c))
            prev = heights[r][c]
            dfs(r + 1, c, prev, visited)
            dfs(r - 1, c, prev, visited)
            dfs(r, c + 1, prev, visited)
            dfs(r, c - 1, prev, visited)


        for c in range(COLS):
            dfs(0, c, heights[0][c], pac)
            dfs(ROWS - 1, c, heights[ROWS - 1][c], atl)
        for r in range(ROWS):
            dfs(r, 0, heights[r][0], pac)
            dfs(r, COLS - 1, heights[r][COLS - 1], atl)
        
        for r, c in pac:
            if (r, c) in atl:
                res.append([r, c])
        return res
        