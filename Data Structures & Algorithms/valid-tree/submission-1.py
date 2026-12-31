class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # what is valid tree?
        # all node are connected and acyclical
        # big idea: for each node which check the wehter the node it is connected to is connected to each other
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
