"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        hashmap={}
        def dfs(current):
            if current in hashmap:
                return hashmap[current]
            #make a new node 
            #explore the neighbors from the adj_list
            deepcopy=Node(current.val)
            hashmap[current]=deepcopy

            for nei in current.neighbors:
                deepcopy.neighbors.append(dfs(nei))
            return deepcopy
        return dfs(node)


