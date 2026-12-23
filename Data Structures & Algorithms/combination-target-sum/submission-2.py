class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        subList=[]
        def dfs(i,curSum,subList):
            if i>=len(nums) or curSum>target:
                return
            if curSum==target:
                res.append(subList.copy())
                return
            # curSum+=nums[i]
            subList.append(nums[i])
            dfs(i,curSum+nums[i],subList)
            subList.pop()
            dfs(i+1,curSum,subList)
            return
        dfs(0,0,subList)
        return res


        