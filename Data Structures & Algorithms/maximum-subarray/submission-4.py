class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        running=[]
        running.append(nums[0])
        ans=-10001
        for i,val in enumerate(nums):
            if i==0:
                ans=max(running[-1],ans)
                continue
                
            elif val>running[i-1]+val:
                running.append(val)
            else:
                running.append(running[i-1]+val)
            ans=max(running[-1],ans)
        ans=max(running[-1],ans)
    
        
       
        return ans
            


        