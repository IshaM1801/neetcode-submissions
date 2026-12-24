class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        cur=""
        res=[]
        k=n
        def dfs(curr,i,c):
            cur=curr
            nonlocal k
            if c>i or i>k:
                
                return 
            elif i==k:
                a=cur
                
                for i in range(c,k):
                    a+=")"
               
                res.append(a)
                return
           
                
            dfs(cur + "(",i+1,c)
                
                
            dfs(cur+ ")",i,c+1)
                
        dfs("",0,0)
        
        return res



        