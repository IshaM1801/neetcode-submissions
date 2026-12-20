class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets=[]
        def hi(val):
            nonlocal subsets
            if not subsets:
                subsets.append([val])
                subsets.append([])
            else:
                for subset in subsets.copy():
                    subsets.append(subset + [val])
                
            return subsets
            
        for i in nums:
            hi(i)
        return subsets
        