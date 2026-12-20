class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets=[[]]
        def sub(nums,index):
            nonlocal subsets
            if index==len(nums):
                return subsets
            if index<len(nums):
                for subset in subsets.copy():
                    subsets.append(subset + [nums[index]] )
            return sub(nums,index+1)
        subsets=sub(nums,0)
        return subsets


        