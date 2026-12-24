"""
# Definition for a Node.
"""
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


from typing import Optional
from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        
        visited_node = {node.val: Node(node.val)}
        curr = deque([node])
    
        while curr:
            popped_node = curr.popleft()
            val, ns = popped_node.val , popped_node.neighbors
            
            for n in ns:
                if n.val not in visited_node:
                    visited_node[n.val] = Node(n.val)
                    curr.append(n)
                visited_node[val].neighbors.append(visited_node[n.val])

        return visited_node[node.val]