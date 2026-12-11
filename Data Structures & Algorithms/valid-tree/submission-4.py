class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            return True
        R=len(edges)
        C=len(edges[0])
        adj=[[] for i in range(n)]
        visited=set()
        for x,y in edges:
            adj[x].append(y)
            adj[y].append(x)
        def dfs(node,parent):
            if node in visited:
                return False
            
            visited.add(node)
            print(visited)
            l=adj[node]
            for v in l:
                if v==parent:
                    continue
                if not dfs(v,node):
                    return False
            return True

        return dfs(0,-1) and len(visited)==n

        