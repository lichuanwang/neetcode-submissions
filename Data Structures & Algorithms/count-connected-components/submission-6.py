class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # build the adjacency list
        nodes = {i:[] for i in range(n)}
        for k,v in edges:
            nodes[k].append(v)
            nodes[v].append(k)
        visited = set()
        def dfs(curr, prev, repeated):
            if curr in repeated: return True
            if curr in visited: return False
            repeated.add(curr)
            visited.add(curr)
            for v in nodes[curr]:
                if v == prev: continue
                if not dfs(v, curr, repeated):
                    return False
            return True
        count = 0
        for k, v in nodes.items():
            if dfs(k, -1, set()):
                count += 1
        return count
        