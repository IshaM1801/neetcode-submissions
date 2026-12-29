class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        running=[]
        running.append(nums[0])
        for i,val in enumerate(nums):
            if i==0:
                continue
                
            elif val>running[i-1]+val:
                running.append(val)
            else:
                running.append(running[i-1]+val)
    
        ans=-10001
        for i in running:
            ans=max(i,ans)
        return ans
            


        