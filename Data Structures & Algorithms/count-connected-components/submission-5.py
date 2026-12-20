class Solution:
    
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count=n
        parent=[i for i in range(n)]
        rank=[1]*n

        def find(n):
            if n!=parent[n]:
                parent[n]=find(parent[n])
            return parent[n]


        def union(n1,n2):
            nonlocal count
            p1,p2=find(n1),find(n2)
            if p1!=p2:
                if rank[p1]>rank[p2]:
                    parent[p2]=p1
                elif rank[p2]>rank[p1]:
                    parent[p1]=p2
                else:
                    parent[p2]=p1
                    rank[p1]+=1
                count-=1


        for u,v in edges:
            union(u,v)
        return count





        


        
        