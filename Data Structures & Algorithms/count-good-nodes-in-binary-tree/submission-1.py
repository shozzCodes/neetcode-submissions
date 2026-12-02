# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
            good = 0
            l = [float('-inf')]
            def dfs(r:TreeNode):
                nonlocal good
                if r is None:
                    return
                if r.val >= l[-1]:
                    good += 1
                l.append(max(r.val, l[-1]))
                
                dfs(r.left)
                dfs(r.right)
                l.pop()
            dfs(root)

            return good