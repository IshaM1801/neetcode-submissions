class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left=1
        hours=0
        right=max(piles)+1
        while left<=right:
            
            mid=left+((right-left)//2)
            print(hours,left,right,mid)
            hours=0
            for i in piles:
                d=i//mid
                r=i%mid
                if r>0:
                    d=d+1
                hours=hours+d
               
            if hours>h:
                left=mid+1
               
              
            else:
                right=mid-1
                
           
            
        print(hours)
        return left

        