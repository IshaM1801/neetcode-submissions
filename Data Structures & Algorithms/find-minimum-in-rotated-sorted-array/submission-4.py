class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l=len(nums)
        if l==1:
            return nums[0]
        for ind,i in enumerate(nums):
            if ind>0:
                if ind==l-1 and i>nums[ind-1]:
                    return nums[0]
                if i>nums[ind-1]:
                    continue
                else:
                    return i
                
        return nums[0]
        