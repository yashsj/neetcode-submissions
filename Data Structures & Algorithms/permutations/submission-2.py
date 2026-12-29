class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #[1,2,3]
        res=[]
        subList=[]
        def dfs(i):
            if len(subList)==len(nums):
                res.append(subList.copy())
                return
            
            for i in range(len(nums)):
                if nums[i] in subList:
                    continue
                subList.append(nums[i])
                dfs(i)
                subList.pop()
        dfs(0)
        return res

        #O(N!N)
            



        