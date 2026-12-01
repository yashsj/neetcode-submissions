class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count=0
        R=len(grid)
        C=len(grid[0])

        def dfs(grid,i,j):
            if i<0 or j<0 or i>=R or j>=C or grid[i][j]=='0':
                return 0 
            grid[i][j]='0'
            dfs(grid,i+1,j)
            dfs(grid,i,j+1)
            dfs(grid,i-1,j)
            dfs(grid,i,j-1)
            return 1

        for i in range(R):
            for j in range(C):
                if grid[i][j]=='1':
                    dfs(grid,i,j)
                    count+=1
        return count
                
        