class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pac=set()
        atl=set()
        R=len(heights)
        C=len(heights[0])
        ans=[]
        

        def dfs(r,c,visit,prev):
            if r<0 or c<0 or r==R or c==C or (r,c) in visit or prev > heights[r][c]:
                return
            visit.add((r,c))
            dfs(r+1,c,visit,heights[r][c])
            dfs(r-1,c,visit,heights[r][c])
            dfs(r,c+1,visit,heights[r][c])
            dfs(r,c-1,visit,heights[r][c])

        
        for r in range(R):
            dfs(r,0,pac,heights[r][0])
            dfs(r,C-1,atl,heights[r][C-1])

        for c in range(C):
            dfs(0,c,pac,heights[0][c])
            dfs(R-1,c,atl,heights[R-1][c])
        
        for i in range(R):
            for j in range(C):
                if (i,j) in pac and (i,j) in atl:
                    ans.append([i,j])
        return ans
        #O(M*N)
        #O(M*N)




  