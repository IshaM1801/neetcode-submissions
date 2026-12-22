class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        def dfs(i,curr,total):
            nonlocal res
            res.append(curr.copy())
            if total==len(nums):
                return
            for j in range(i,len(nums)):
                if j>i and nums[j]==nums[j-1]:
                    continue
                curr.append(nums[j])
                dfs(j+1,curr,total+1)
                curr.pop()
        dfs(0,[],0)
        return res
                
