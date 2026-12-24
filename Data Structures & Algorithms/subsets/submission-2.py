class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        res=[]
        subList=[]
        def dfs(i,curSum):
            if i>=len(nums):
                res.append(subList.copy())
                return
            
            #include
            subList.append(nums[i])
            dfs(i+1,curSum+nums[i])

            #exclude
            subList.pop()
            dfs(i+1,curSum)

        dfs(0,0)
        return res

        