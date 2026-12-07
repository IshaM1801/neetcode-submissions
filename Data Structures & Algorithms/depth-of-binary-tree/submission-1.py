# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth=0
        while (root!=None):
            depth=self.maxDepth(root.right)
            depth=max(depth,self.maxDepth(root.left))
            return 1+depth
        if root==None:
            return 0
        print(depth)
        
        
        