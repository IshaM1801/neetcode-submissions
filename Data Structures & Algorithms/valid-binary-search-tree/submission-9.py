# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def checkright(self, blueprint: int, root:Optional[TreeNode])-> bool:
        if root.right and root.right.val<blueprint and self.checkright(blueprint,root.right):
            return True
        elif root.right==None:
            return True
        else:
            return False
        
    def checkleft(self, blueprint: int, root:Optional[TreeNode])-> bool:
        if root.left and root.left.val>blueprint and self.checkleft(blueprint,root.left):
            return True
        elif root.left==None:
            return True
        else:
            return False
        
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        left,right=False,False
        while(root!=None):
            if root.left and root.left.val<root.val:    
                left= self.checkright(root.val,root.left) and self.isValidBST(root.left) 
            
            if root.right and root.right.val>root.val:
                
                right= self.checkleft(root.val,root.right) and self.isValidBST(root.right) 
            if root.left==None:
                left=True
            if root.right==None :
                right=True
            return left and right
        if (root==None):
            return True
        
        