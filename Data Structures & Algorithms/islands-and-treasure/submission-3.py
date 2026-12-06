class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        R=len(grid)
        C=len(grid[0])
        visited=set()
        q=deque()
        count=0
        def dfs(i,j):
            if i<0 or j<0 or i>=R or j>=C or grid[i][j]==-1 or (i,j) in visited:
                return
            visited.add((i,j))
            q.append([i,j])
            return

        for i in range(R):
            for j in range(C):
                if grid[i][j]==0:
                    q.append([i,j])
                    visited.add((i,j))
        while q:
            length=len(q)
            for i in range(length):
                x,y=q.popleft()
                grid[x][y]=count
                dfs(x+1,y)
                dfs(x-1,y)
                dfs(x,y+1)
                dfs(x,y-1)
            count+=1



                