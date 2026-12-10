class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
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
        
        ans=[]
        while q:
            c=q.popleft()
            ans.append(c)
    
            if c in adj:
                for x in adj[c]:
                    indegree[x]-=1
                    if indegree[x]==0:
                        q.append(x)
            
        return ans if len(ans)==numCourses else []
        #O(V+E)
        #O(V+E)



        
        


        

            


        