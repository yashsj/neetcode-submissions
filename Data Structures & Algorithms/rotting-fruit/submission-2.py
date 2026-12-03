class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visited=set()
        q=deque()
        R=len(grid)
        C=len(grid[0])
        minutes=0
        self.count=0
        def helper(i,j):
            if i <0 or i==R or j<0 or j==C or grid[i][j]==0 or (i,j) in visited:
                return
            visited.add((i,j))
            q.append([i,j])
            self.count-=1
            return


        for i in range(R):
            for j in range(C):
                if grid[i][j]==2:
                    q.append([i,j])
                    visited.add((i,j))
                if grid[i][j]==1:
                    self.count+=1
        if self.count==0:
            return 0
        while q:
            length=len(q)
            for i in range(length):
                x,y=q.popleft()
                helper(x+1,y)
                helper(x-1,y)
                helper(x,y+1)
                helper(x,y-1)
            minutes+=1
        return minutes-1 if self.count==0 else -1 
        # 1 0 1
        # 0 2 0
        # 1 0 1

                

