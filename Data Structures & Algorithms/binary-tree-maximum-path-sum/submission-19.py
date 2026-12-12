# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        answer=[]
        def maxpath(root):
            left_gain,right_gain=-1001,-1001
            while(root!=None):
                if root.left:
                    left_gain=maxpath(root.left)
                
                if root.right:
                    right_gain=maxpath(root.right)
                if not root.right and not root.left:
                    return root.val
                max_gain=max(right_gain,left_gain)
                
                if (root.val+left_gain+right_gain>max_gain or root.val+left_gain>max_gain or root.val+right_gain>max_gain or max_gain>root.val+max_gain) and max_gain!=-1001:
                    if root.val+left_gain+right_gain>max_gain:
                        answer.append(root.val+left_gain+right_gain)
                    elif root.val+left_gain>max_gain:
                        answer.append(root.val+left_gain)
                    elif root.val+right_gain>max_gain:
                        answer.append(root.val+right_gain)
                    elif max_gain>root.val+max_gain:
                        answer.append(max_gain)    
                    max_gain=root.val+max_gain
                if root.val>max_gain:
                    answer.append(root.val)
                    max_gain=root.val
                return max_gain
        a= maxpath(root)
        b=-10001
        
        for i in answer:
            b=max(b,i)
        
        return max(a,b)