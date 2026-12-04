"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        old_to_new = {}
        visited = set()
        curr, new_head = None, None
        q = deque([node])

        while q:
            curr_node = q.popleft()

            if curr_node in visited:
                continue

            visited.add(curr_node)

            if curr_node not in old_to_new:
                old_to_new[curr_node] = Node(curr_node.val)

            if not new_head:
                new_head = old_to_new[curr_node]

            curr = old_to_new[curr_node]
            q.extend(curr_node.neighbors)

            for neighbor in curr_node.neighbors:
                if neighbor not in visited:
                    q.append(neighbor)

                if neighbor not in old_to_new:
                    old_to_new[neighbor] = Node(neighbor.val)

                curr.neighbors.append(old_to_new[neighbor])

        return new_head
            
