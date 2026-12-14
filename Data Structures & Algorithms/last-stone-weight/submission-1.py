class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        reverse=[-i for i in stones]
        heapq.heapify(reverse)

        while len(reverse)>1:
            first=-heapq.heappop(reverse)
            second=-heapq.heappop(reverse)
            
            if first==second:
                continue
            elif first<second:
                heapq.heappush(reverse, -1(*second-first))
            elif second<first:
                heapq.heappush(reverse, -1*(first-second))
        if len(reverse)==0:
            heapq.heappush(reverse,0)
        return -1*reverse[0]
        