import math
import heapq 
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        point={}
        for ind,i in enumerate(points):
            
            distance=math.sqrt(math.pow(abs(i[0]),2)+math.pow(abs(i[1]),2))
            if distance not in point:
                point[distance]=[i]
            else:
                point[distance].append(i)
        distances=[i for i in point.keys()]
        
        heapq.heapify(distances)
        ans=[]
        
        while len(distances)>0 and k>0:
            if len(point[distances[0]])>1:
                
                for i in point[heapq.heappop(distances)]:
                    if k>0:
                        k-=1
                        ans+=[i]

            else:
                ans+= [i for i in point[heapq.heappop(distances)]]
                k-=1
        return ans



        