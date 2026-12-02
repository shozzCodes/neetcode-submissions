# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def tree_path(self, root: TreeNode, tar: TreeNode)-> list:
        path = []   
        def dfs(root:TreeNode, tar:TreeNode):
            if root is None:
                return False
            path.append(root)
            if root.val == tar.val:
                return True
            if dfs(root.left, tar):
                return True
            if dfs(root.right, tar):
                return True
            path.pop()
        dfs(root, tar)
        return path
        
        
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        p_path = self.tree_path(root, p)
        q_path = self.tree_path(root, q)
        lca = None
        for i in range(min(len(p_path), len(q_path))):
            if p_path[i] == q_path[i]:
                lca = q_path[i]
            
        return lca
        