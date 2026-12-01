from typing import List
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxCount=0
        R=len(grid)
        C=len(grid[0])
        #newgrid=grid.deepcopy()
        directions=[[1,0],[0,1],[0,-1],[-1,0]]
        visited=set()

        def dfs(i,j):
            if i<0 or j<0 or i>=R or j>=C or grid[i][j]==0 or (i,j) in visited:
                return 0

            # if grid[i][j]==1:
            #     return 1
            visited.add((i,j))
            # for x,y in directions:
            #     dfs(grid,i+x,i+y)
            return (dfs(i+1,j)+dfs(i,j+1)+dfs(i-1,j)+dfs(i,j-1)+1)
             

        for i in range(R):
            for j in range(C):
                if grid[i][j]==1:
                    maxCount=max(maxCount,dfs(i,j))
        return maxCount
                


            


        