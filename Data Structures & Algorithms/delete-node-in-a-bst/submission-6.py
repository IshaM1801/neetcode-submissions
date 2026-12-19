# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        original=root
        if root.val==key and not root.left and not root.right:
            root=None
            return None
        def findleft(root):
            if root.left:
                return findleft(root.left)
            else:
                return root

        def delete(root,key):
            if root==None:
                return None
            while(root!=None):
                if root.right and root.right.val==key:
                    if root.right.right and root.right.left:
                        place=findleft(root.right.right)
                        place.left=root.right.left
                        root.right.left=None
                        root.right=root.right.right
                    elif root.right.right:
                        root.right=root.right.right
                    elif root.right.left:
                        root.right=root.right.left
                    else:
                        root.right=None
                    return original 
                elif root.left and root.left.val==key:
                    if root.left.right and root.left.left:
                        place=findleft(root.left.right)
                        place.left=root.left.left
                        root.left.left=None
                        root.left=root.left.right
                    elif root.left.right:
                        root.left=root.left.right
                    elif root.left.left:
                        root.left=root.left.left
                    else:
                        root.left=None
                    return original 
                elif root and root.val==key:
                    if root.right and root.left:
                        place= findleft(root.right)
                        place.left=root.left
                        root.left=None
                        a=root.right
                        root.right=None
                        return a
                    elif root.right:
                        return root.right
                    else:
                        return root.left
                elif root.val>key:
                    return delete(root.left,key)
                else:
                    return delete(root.right,key) 
                          
        a=delete(root,key)
        return a if a!=None else root
            
        