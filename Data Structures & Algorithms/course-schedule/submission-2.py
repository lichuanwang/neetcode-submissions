class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 2 [0, 1]
        # 2 [0, 1][1,0]
        # 3 [0, 1][1, 2]
        # 3 [0, 1][2, 1]

        # False if we find anything that is the reverse of the other one:
        # [0, 1][1, 0]
        courses = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            courses[crs].append(pre)
        visited = set()
        def dfs(crs):
            if crs in visited: return False
            if courses[crs] == []: return True
            visited.add(crs)
            for p in courses[crs]:
                if not dfs(p):
                    return False
            visited.remove(crs)
            courses[crs] = []
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True



        