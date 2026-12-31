class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # what is valid tree?
        # all node are connected and acyclical
        # 1. built an undirected adjacency list
        # 2. have a prev variable that prevent us from visiting the round way
        # between two nodes
        # 3. have a visited set to check if we can visit all nodes in one dfs run
        if not n:
            return True
        nodes = {i:[] for i in range(n)}
        # defining undirected graph
        for k,v in edges:
            nodes[k].append(v)
            nodes[v].append(k)
        visited = set()
        def dfs(current, prev):
            if current in visited: return False
            visited.add(current)
            for v in nodes[current]:
                if v == prev: continue
                if not dfs(v, current): return False
            return True


        
        notCyle = dfs(0, -1)
        return notCyle and len(visited) == n
