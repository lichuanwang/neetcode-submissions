class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        visited = {}
        def dfs(r, c):
            if min(r,c) < 0 or r == m or c == n: return 0
            if r == m - 1 and c == n - 1: return 1
            if (r,c) in visited: return visited[(r,c)]
            down = dfs(r + 1, c)
            right = dfs(r, c + 1)
            visited[(r,c)] = right + down
            return right + down
        return dfs(0,0)
        