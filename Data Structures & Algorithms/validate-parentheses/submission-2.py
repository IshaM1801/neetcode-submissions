class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        top=''
        for i in s:
            print(i)
            if i=='(' or i=='{' or i=='[':
                stack.append(i)
            elif (stack) and (i==')' or i=='}' or i==']' ):
                top=stack.pop()
                if i==')' and top =='(':
                    continue
                if i=='}' and top =='{':
                    continue
                if i==']' and top =='[':
                    continue
                else:
                    return False
            elif not stack:
                return False
        
            print (stack,"top",top)
        print (stack)

        return not stack

        