class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack=[]
        index=0
        l=len(s)
        while index<l:
            stack.append(s[index])
            
            if stack[-1]==")":
                a=[]
                while stack[-1]!="(":
                    stack.pop()
                    a.append(stack[-1])
      
                stack.pop()
                for i in a:
                    if i!="(":
                        stack.append(i)
            
            index+=1
        ans=""
        for i in stack:
            ans+=i
        return ans
                    
                
                


