# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        def hi(root):
     
            if root.left==None:
                return root.val
            if root.right==None:
                return root.val
            if root.val==2:
                return (hi(root.left) or hi(root.right))
            else:
                return (hi(root.left) and hi(root.right))
        if hi(root)==1:
            return True
        else:
            return False
        
            