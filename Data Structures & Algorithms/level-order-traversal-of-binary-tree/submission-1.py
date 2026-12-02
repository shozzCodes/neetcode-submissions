from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        ans = []
        q = deque()
        q.append(root)
        while q:
            temp = []
            for _ in range(len(q)):
                curr:TreeNode = q.popleft()
                if curr is None:
                    continue
                q.append(curr.left)
                q.append(curr.right)
                temp.append(curr.val)
            if temp:
                ans.append(temp)

        return ans