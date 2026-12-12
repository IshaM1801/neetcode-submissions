class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        left=[-1 for i in range(len(heights))]
        right=[len(heights) for i in range(len(heights))]
        stack.append(0)
        a=-1
        for ind, i in enumerate(heights):
           
            if stack:
                if i<=heights[stack[-1]]:
                    while stack and heights[stack[-1]]>i:
                        right[stack[-1]]=ind
                        stack.pop()
                    if ind!=0:
                        stack.append(ind)
                elif i>heights[stack[-1]] :
                    stack.append(ind)
           
        stack=[]
        stack.append(len(heights)-1)
   
        for ind, i in reversed(list(enumerate(heights))):
           
            if stack:
                if i<=heights[stack[-1]]:
                    while stack and i<heights[stack[-1]]:
                        
                        left[stack[-1]]=ind
                        stack.pop()
                    if ind!=len(heights)-1:
                        stack.append(ind)
                       
                elif i>heights[stack[-1]]:
                    
                    stack.append(ind)
        for i in range(len(heights)):
            width=right[i]-left[i]-1
            height=heights[i]
            area=width*height
            a=max(a,area)
           
            
           
       
        return a
        