class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #0,1  1->0 (1 before 0)
        adj={}
        indegree=[0]*numCourses
        q=deque()
        for x,y in prerequisites:
            if y not in adj:
                adj[y]=[]
            adj[y].append(x)
            indegree[x]+=1
        
        for i in range(len(indegree)):
            if indegree[i]==0:
                q.append(i)
        
        count=0
        while q:
            c=q.popleft()
            count+=1
            if c in adj:
                for x in adj[c]:
                    indegree[x]-=1
                    if indegree[x]==0:
                        q.append(x)
            
        return count==numCourses
        #O(V+E)
        #O(V+E)



        
        


        

            

