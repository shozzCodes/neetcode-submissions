# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        queue = deque()
        queue.append(root)
        ans = []
        while queue:
            temp = []
            for _ in range(len(queue)):
                curr:TreeNode = queue.popleft()
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
                temp.append(curr.val)
            ans.append(temp.pop())
        return ans
