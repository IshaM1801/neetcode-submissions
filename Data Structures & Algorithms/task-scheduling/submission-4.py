class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count={}
        if n==0  :
            return len(tasks)
        for i in tasks:
            if i not in count:
                count[i]=0
            count[i]+=1
        heap = [(-freq, letter) for letter, freq in count.items()]
        heapq.heapify(heap)
        cycle=0
        while heap:
            greatest=heapq.heappop(heap)
            count[greatest[1]]-=1
            if count[greatest[1]]==0:
                    del count[greatest[1]]
            cycle+=1
            k=n
            while k > 0:
                if not heap and k>0:
                    if not count:
                        return cycle
                    k-=1
                    cycle+=1
                    continue
                greatest=heapq.heappop(heap)
                count[greatest[1]]-=1
                if count[greatest[1]]==0:
                    del count[greatest[1]]
                k-=1
                cycle+=1
            heap=[]
            for letter, freq in count.items():
                if freq>0:
                    heap+=[(-freq,letter)]
            if heap:
                heapq.heapify(heap)
            else:
                return cycle
        return cycle


        