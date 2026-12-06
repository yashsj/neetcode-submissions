class Solution:
    def solve(self, board: List[List[str]]) -> None:
        R,C=len(board),len(board[0])
        visted=set()
        def dfs(r,c):
            if r<0 or c<0 or r==R or c==C or (r,c) in visted or board[r][c]=="X":
                return
            if board[r][c]=="O":
                board[r][c]="Y"
            visted.add((r,c))   
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r-1,c)
            dfs(r,c+1)
            return   

        for i in range(R):
            for j in range(C):
                if board[i][j]=="O" and i==0 or j==0 or i==R-1 or j==C-1:
                    dfs(i,j)
        # print(board)
        for i in range(R):
            for j in range(C):
                if board[i][j]=="O":
                    board[i][j]="X"
                if board[i][j]=="Y":
                    board[i][j]="O"
        #O(M*N)
        #O(M*N)
