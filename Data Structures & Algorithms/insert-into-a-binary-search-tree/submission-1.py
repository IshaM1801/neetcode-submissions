# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root==None:
            root=TreeNode(val)
            return root
        original=root
        def find(root,val):
            if root==None:
                return None
            while (root!=None):
                if val>root.val:
                    if root.right:
                        return find(root.right,val)
                    else:
                        root.right=TreeNode(val)
                        return original
                if val<root.val:
                    if root.left:
                        return find(root.left,val)
                    else:
                        root.left=TreeNode(val)
                        return original
        return find(root,val)
                
                
