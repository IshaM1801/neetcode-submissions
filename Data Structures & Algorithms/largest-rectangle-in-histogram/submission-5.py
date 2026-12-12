class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        l=len(heights)
        left=[-1 for i in range(l)]
        right=[l for i in range(l)]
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
        stack.append(l-1)
   
        for ind, i in reversed(list(enumerate(heights))):
           
            if stack:
                if i<=heights[stack[-1]]:
                    while stack and i<heights[stack[-1]]:
                        
                        left[stack[-1]]=ind
                        stack.pop()
                    if ind!=l-1:
                        stack.append(ind)
                       
                elif i>heights[stack[-1]]:
                    
                    stack.append(ind)
        for i in range(l):
            width=right[i]-left[i]-1
            height=heights[i]
            area=width*height
            a=max(a,area)
           
            
           
       
        return a
        