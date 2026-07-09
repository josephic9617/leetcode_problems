from collections import defaultdict, deque
from typing import List

class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:
        graph = defaultdict(list)
        for u, v, dist in roads:
            graph[u].append((v, dist))
            graph[v].append((u, dist))

        ans = float('inf')
        queue = deque([1])
        visited = set([1])

        while queue:
            node = queue.popleft()

            for neighbor, dist in graph[node]:
                ans = min(ans, dist)

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return ans