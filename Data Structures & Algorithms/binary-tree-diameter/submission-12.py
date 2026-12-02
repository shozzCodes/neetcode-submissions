# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter : int = 0
        def depth(r:TreeNode):
            nonlocal diameter
            if r is None:
                return 0
            left = depth(r.left)
            right = depth(r.right)
            diameter = max(diameter, left + right)
            return 1 + max(left, right)
        depth(root)
        return diameter
