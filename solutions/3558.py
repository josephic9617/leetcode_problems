from collections import deque, defaultdict

class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        MOD = 10**9 + 7
        
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        queue = deque([(1, 0)])
        
        visited = {1}
        
        max_depth = 0
        
        while queue:
            curr_node, curr_depth = queue.popleft()
            max_depth = max(max_depth, curr_depth)
            
            for neighbor in adj[curr_node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, curr_depth + 1))
        
        if max_depth == 0:
            return 0
            
        return pow(2, max_depth - 1, MOD)