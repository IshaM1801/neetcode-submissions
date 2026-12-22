# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        ans=[]
        def pot(root):
            nonlocal ans
            if root==None:
                return
            
            ans.append(root.val)
            pot(root.left)
            pot(root.right)
            return ans
            

        def search(root,val):
            nonlocal ans
            if root==None:
                return None
            if root.val==val:
                return root
            elif root.val<val:
                return search(root.right,val)
            elif root.val>val:
                return search(root.left,val)
        return search(root,val)
            
        
