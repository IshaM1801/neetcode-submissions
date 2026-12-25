class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        phone = {
    2: "abc",
    3: "def",
    4: "ghi",
    5: "jkl",
    6: "mno",
    7: "pqrs",
    8: "tuv",
    9: "wxyz",
}
        res=[]
        if digits=="":
            return res
        
        def backtrack(curr,a):
            nonlocal res
            if len(curr)==len(digits):
                res.append(curr)
                return
            for i in range(a,len(digits)):               
                if int(digits[i]) in phone:
                    for k in phone[int(digits[i])]:
                        curr+=k
                        backtrack(curr,i+1)
                        curr=curr[:-1]
        backtrack("",0)
        return res


        