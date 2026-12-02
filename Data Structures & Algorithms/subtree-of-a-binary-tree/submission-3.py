# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def preOrd(self, root:TreeNode):
        arr = []
        def helper(r:TreeNode):
            if r is not None:
                arr.append(r.val)
                helper(r.left)
                helper(r.right)
            else:
                arr.append(None)
        helper(root)
        return arr
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if root is None:
            return False
        
        main = self.preOrd(root)
        subT = self.preOrd(subRoot)
        if main == subT:
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)