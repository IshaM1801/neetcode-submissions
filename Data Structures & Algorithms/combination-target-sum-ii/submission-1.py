class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        candidates.sort()
        index=0
        def dfs(i,curr,total):
            nonlocal index
            if total==target:
                res.append(curr.copy())
            for j in range(i,len(candidates)):
                if j>i and  candidates[j] == candidates[j - 1]:
                    continue
                if total+candidates[j]>target and j!=0:
                    return
                curr.append(candidates[j])
                dfs(j+1,curr,total+candidates[j])
                curr.pop()
        dfs(0,[],0)
        return res

        