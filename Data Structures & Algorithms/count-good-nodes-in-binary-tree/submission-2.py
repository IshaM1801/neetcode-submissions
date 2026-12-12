# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        blueprint=root.val
        
        def gn(root,blueprint):
            left,right=0,0
            
            

            if root and root.left:
                if root.left.val>=blueprint:
                    left=1+gn(root.left,root.left.val)
                else:
                    left=gn(root.left,blueprint)
                
            if root and root.right:
                if root.right.val>=blueprint:
                    right=1+gn(root.right,root.right.val)
                else:
                    right=gn(root.right,blueprint)
                
            if root==None or (root.right==None and root.left==None) :
                return 0
            return left+right

                
                
            
        return 1+gn(root,root.val)
        