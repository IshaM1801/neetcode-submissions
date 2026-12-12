class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        start=0
        m=-10001
        l=len(nums)
        im=-10001
        largest=[]
        while start+k<=l:
            
            if im!=-10001 and im<start  :
                print(im)
                m=-10001
            if  m!=-10001 and nums[start+k-1]>m :
                print(m)
                m=nums[start+k-1]
                im=start+k-1

            if m==-10001:
                for i in range(k):
                    if nums[start+i]>m:
                        m=nums[start+i]
                        im=start+i
            largest.append(m)
            start+=1
        return largest

        