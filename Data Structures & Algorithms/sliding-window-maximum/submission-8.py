import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        start=0
        large=[]
        max_heap=[]
        l=len(nums)
        while start+k<=l:
            if start==0:
                for i in range(0,k):
                    heapq.heappush(max_heap,(-nums[i],i))
            else:
                heapq.heappush(max_heap,(-nums[start+k-1],start+k-1))
                while (max_heap[0][1]<start):
                    heapq.heappop(max_heap)
                
            
            large.append(-max_heap[0][0])
            
            start+=1
        return large