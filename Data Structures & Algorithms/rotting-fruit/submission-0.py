class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid: return -1
        rows, cols = len(grid), len(grid[0])
        q = deque()
        visited = set()
        newRot = False
        def rot(r,c):
            nonlocal newRot
            if r < 0 or r == rows or c < 0 or c == cols or (r,c) in visited or grid[r][c] == 0: return
            q.append((r,c))
            grid[r][c] = 2
            visited.add((r,c))
            newRot = True
        # get all rotten fruit position
        for r in range(rows):
            for c in  range(cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                    visited.add((r,c))
        minutes = 0
        while q:
            newRot = False
            for i in range(len(q)):
                r,c = q.popleft()
                rot(r + 1, c)
                rot(r - 1, c)
                rot(r, c + 1)
                rot(r, c - 1)
            if newRot: 
                minutes += 1
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1
        return minutes
        # 1 1 0
        # 0 1 1
        # 0 1 2






        # bfs to count minute 
        # check if there is still 1 exists in the grid (n * m)


        