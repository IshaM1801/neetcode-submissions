# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (p and not q) or (q and not p) :
            return False
        if (not p and not q):
            return True
        if p and q:
            if p.val==q.val:
              

                return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
            else:
                return False
  
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        while(root!=None):
       
            return self.isSameTree(root,subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        
        return False
        