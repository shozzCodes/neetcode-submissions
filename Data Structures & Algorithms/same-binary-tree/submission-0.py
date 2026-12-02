# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preOrd(self, root:TreeNode, ans:list):
        if root is None:
            ans.append(None)
            return
        
        ans.append(root.val)
        self.preOrd(root.left, ans)
        self.preOrd(root.right, ans)
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        x = []
        y = []
        self.preOrd(p, x)
        self.preOrd(q, y)
        return x == y
        


        
        