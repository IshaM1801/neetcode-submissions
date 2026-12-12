class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        output=[0 for i in range(len(temperatures))]
        for index, n in enumerate(temperatures):
            if index>0 and n>temperatures[index-1]:
                while stack and n>temperatures[stack[-1]]:
                        output[stack[-1]]=index-stack[-1]
                        stack.pop()
                        
            stack.append(index)
           
        return output

        