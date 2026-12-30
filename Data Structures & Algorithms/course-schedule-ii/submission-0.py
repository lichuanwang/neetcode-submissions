class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        courses = {i:[] for i in range(numCourses)}
        res = []
        added = set()
        visited = set()
        def dfs(crs):
            if crs in visited: return False
            if courses[crs] == []:
                if crs not in added:
                    res.append(crs)
                    added.add(crs)
                return True
            visited.add(crs)
            for pre in courses[crs]:
                if not dfs(pre):
                    return False
            visited.remove(crs)
            courses[crs] = []
            if crs not in added:
                res.append(crs)
                added.add(crs)
            return True
        
        for crs, pre in prerequisites:
            courses[crs].append(pre)
        
        for crs, pre in courses.items():
            if not dfs(crs):
                return []
        return res

        