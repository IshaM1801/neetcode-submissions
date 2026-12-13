import heapq
class KthLargest:
    heap=[]
    kth=0
    def __init__(self, k: int, nums: List[int]):
        self.heap=[-i for i in nums]
        heapq.heapify(self.heap)
        self.kth=k
        
    def add(self, val: int) -> int:
        heapq.heappush(self.heap,-val)
        hi=self.heap.copy()
        
     
        i=self.kth
        while i>1:
            heapq.heappop(hi)
            i-=1
          
        if hi:
            return -1*hi[0]
        
        