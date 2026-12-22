class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res=[]
        def dfs(i,curr,total):
            if total==k:
                res.append(curr.copy())
                return
            for j in range(i,n+1):
                if total>k:
                    return 
                curr.append(j)
                dfs(j+1,curr,total+1)
                curr.pop()
        dfs(1,[],0)
        return res
            

        