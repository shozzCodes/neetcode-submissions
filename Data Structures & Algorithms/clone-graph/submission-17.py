"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        graph: dict[int,Node] = {}
        vis = []
        def dfs(n:Node):
            if n in vis:
                return
            graph.update({n.val:Node(n.val)})
            vis.append(n)
            for neighbor in n.neighbors:
                if neighbor in vis:
                    continue
                dfs(neighbor)
        dfs(node)
        vis.clear()
        def edges(n:Node):
            if n in vis:
                return
            vis.append(n)
            for neighbor in n.neighbors:
                graph[n.val].neighbors.append(graph[neighbor.val])
                edges(neighbor)
        edges(node)
        return graph[1]