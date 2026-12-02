# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0
        temp = 0
        def helper(r: Node):
            if r is not None:
                nonlocal temp
                temp += 1
                helper(r.left)
                helper(r.right)
                temp -= 1
            else:
                nonlocal depth
                depth = max(depth, temp)
        helper(root)
        return depth 