class Solution:
    def canJump(self, nums: List[int]) -> bool:  
        def jump(goal):
            i=goal-1
            if goal==0:
                return True
            while goal>0 and i>=0:
                if goal-i<=nums[i]:
                    return jump(i)
                i-=1
            return False  
        return jump(len(nums)-1)

        