class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens)==1:
            return int(tokens[0])
        stack=[]
        for i in tokens:
            if (i== "+"):
                a=stack.pop()
                b=stack.pop()
                c=int (a) + int(b)
                stack.append(c)
            elif (i=="-"):
                a=stack.pop()
                b=stack.pop()
                c=int (b) - int(a)
                stack.append(c)
            elif (i=="/"):
                a=stack.pop()
                b=stack.pop()
                c=int (b) / int(a)
                stack.append(c)
            elif (i=="*"):
                a=stack.pop()
                b=stack.pop()
                c=int(b)*int(a)
                stack.append(c)
            else:
                stack.append(i)
        return int(stack.pop())


        