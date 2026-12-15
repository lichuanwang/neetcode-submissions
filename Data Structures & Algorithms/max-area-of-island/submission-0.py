class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        res = 0
        def getMaxArea(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0 or ((r,c) in visited):
                return 0
            visited.add((r,c))
            up = getMaxArea(r + 1, c)
            down = getMaxArea(r - 1, c)
            left = getMaxArea(r, c - 1)
            right = getMaxArea(r, c + 1)
            return up + down + left + right + 1
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r, c) in visited:
                    continue
                curmax = getMaxArea(r, c)
                if curmax > res:
                    res = curmax
        return res 

            
        