class Solution:
    def findMin(self, nums: List[int]) -> int:

        left=0
        right=len(nums)-1
        l=len(nums)
        if l==1:
            return nums[0]
        while left<=right:
            
            mid=left+((right-left)//2)
            print(nums[mid])
            if nums[mid+1]<nums[mid]:
                return nums[mid+1]
            elif nums[mid]+1>nums[mid] and nums[mid-1]>nums[mid]:
                return nums[mid]
            elif nums[left]>nums[right] and nums[mid]>nums[right]:
                    left=mid+1
            elif nums[left]>nums[right] and nums[mid]<nums[right]:
                    right=mid-1
            elif nums[left]<nums[right] and nums[mid]<nums[right]:
                    right=mid-1
            
               
            else:
                return nums[mid]
        return nums[mid]
        