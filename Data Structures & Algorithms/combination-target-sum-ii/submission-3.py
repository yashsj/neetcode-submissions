class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        candidates.sort()#[2,2,2,2,4,6]
        subSet=[]
        def dfs(i,curSum):
            if curSum==target:
                res.append(subSet.copy())
                return
            if i==len(candidates) or curSum>target:
                return
            #inlcude
            subSet.append(candidates[i])
            dfs(i+1,curSum+candidates[i])
            subSet.pop()
            #exclude
            while i+1<len(candidates) and candidates[i]==candidates[i+1]:
                i+=1
            
            dfs(i+1,curSum)
            return


        

        dfs(0,0)
        return res

  