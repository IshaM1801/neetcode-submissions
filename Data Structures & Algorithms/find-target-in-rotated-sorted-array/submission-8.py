class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=0
        l=len(nums)
        a=0
        right=len(nums)-1
        if l==1:
            if nums[0]==target:
                return 0
            return -1
        while left<right:
            
            mid=left+((right-left)//2)

            if nums[mid+1]<nums[mid]:
                a=mid+1
                break
            elif nums[mid]+1>nums[mid] and nums[mid-1]>nums[mid]:
                a=mid
                break
            elif nums[left]>nums[right] and nums[mid]>nums[right]:
                    left=mid+1
            elif nums[left]>nums[right] and nums[mid]<nums[right]:
                    right=mid-1
            elif nums[left]<nums[right] and nums[mid]<nums[right]:
                    right=mid-1
            
               
            else:
                if mid:
                    a=mid
                break
        
        c=[]
        b=[]
        d=[]
        for i in range(l):
            if i>=a:
                c.append(nums[i])
            else:
                b.append(nums[i])
        offset=0
        if target>=c[0] and target<=c[-1]:
            d=c
            offset=len(b)
        else:
            d=b
        
        l, r = 0, len(d) - 1
        print(l,r,d)

        while l <= r:
            
            # (l + r) // 2 can lead to overflow
            m = l + ((r - l) // 2)
            print(l,r,d[m])

            if d[m] > target:
                r = m - 1
            elif d[m] < target:
                l = m + 1
            else:
                return m+offset
        return -1


        

      
                    
        return left
            
        