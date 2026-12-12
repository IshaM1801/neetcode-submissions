class Solution:
    def trap(self, height: List[int]) -> int:
        left=[0] * len(height)
        right=[0] * len(height)
        max_left=0
        max_right=0
        l=len(height)
        ind=0
        total_water=0
        for ind,i in enumerate(height):
            if ind-1>=0:
                max_left=max(max_left,height[ind-1])
              
                left[ind]=max_left
        for i in range(1,l+1):
            max_right=max(max_right,height[(-1)*i])
            right[(-1)*i]=max_right
        for ind,i in enumerate(height):
            lf=min(left[ind],right[ind])
            if i> left[ind]:
                lf=min(i,right[ind])
            
            if lf>0:
                total_water+=(lf-i)
                print(i,total_water)
      
            
        print(left)
        print(right)
        return total_water

        