class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro=-31
        ans=[]
        contains_zero=0
        for i in nums:
            if i==0:
                contains_zero+=1
                continue
            elif pro==-31:
                pro=1
            pro=pro*i
        if pro==-31 or contains_zero>1:
            pro=0
        for i in nums:
            
            if contains_zero==1 or pro==0:
                if i==0:
                    ans.append(pro)
                else:
                    ans.append(0)
            else:
                ans.append(pro//i)
        return ans

        