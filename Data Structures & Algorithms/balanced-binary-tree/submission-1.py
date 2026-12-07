# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        a=True
        def dfs(root):
            nonlocal a
            while(root!=None):
                print(root.val)
                left=dfs(root.left)
                right=dfs(root.right)
                print(left,right)
                if abs(left-right)>1:
                    a = False
                return 1+max(left,right)
            if root==None:
                return 0
        dfs(root)
        return a
        