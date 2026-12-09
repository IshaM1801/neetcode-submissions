# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isinTree(self,root: TreeNode, p: TreeNode) -> bool:
        while (root!=None):
            left=root.left
            right=root.right

            if left==p or right==p or root==p:
                return True
            return self.isinTree(root.left,p) or self.isinTree(root.right,p)
        if root==None:
            return False
    

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ans=TreeNode(0)
        if p.val>q.val:
            temp=p
            p=q
            q=temp
        while root!=None:
            if  (root.right and ((root==p and self.isinTree(root.right,q)))  or (root.left and (root==q and self.isinTree(root.left,p))) ):
                ans=root
                break
            elif  (self.isinTree(root.left,p) and self.isinTree(root.right,q)) or (self.isinTree(root.right,p) and self.isinTree(root.left,q))  :
                ans=root
                break
            else:
                if root.val<p.val:
                    
                    return self.lowestCommonAncestor(root.right,p,q)
                elif root.val>p.val:
                    
                    return self.lowestCommonAncestor(root.left,p,q)
        if root==None:
            return ans
        return ans