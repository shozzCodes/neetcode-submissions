# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def depth(self,r:TreeNode):
        if r is not None:
            left = self.depth(r.left)
            right = self.depth(r.right)
            return 1 + max(left, right)
        else:
            return 0
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        left = self.depth(root.left)
        right = self.depth(root.right)
        diff = left - right
        if abs(diff) > 1:
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)