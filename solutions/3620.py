from collections import defaultdict, deque
from typing import List

class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n = len(online)

        valid_edges = []
        for u, v, cost in edges:
            if online[u] and online[v]:
                valid_edges.append((u, v, cost))

        adj = defaultdict(list)
        in_degree = [0] * n

        for u, v, cost in valid_edges:
            adj[u].append((v, cost))
            in_degree[v] += 1

        queue = deque([i for i in range(n) if in_degree[i] == 0 and online[i]])
        topo_order = []

        while queue:
            u = queue.popleft()
            topo_order.append(u)
            for v, _ in adj[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)

        if 0 not in topo_order or (n - 1) not in topo_order:
            return -1

        unique_costs = sorted(list(set(cost for _, _, cost in valid_edges)))

        if not unique_costs:
            return -1

        def check(min_cost: int) -> bool:
            dp = [float('inf')] * n
            dp[0] = 0

            for u in topo_order:
                if dp[u] == float('inf'):
                    continue
                for v, cost in adj[u]:
                    if cost >= min_cost:
                        if dp[u] + cost < dp[v]:
                            dp[v] = dp[u] + cost

            return dp[n - 1] <= k

        low = 0
        high = len(unique_costs) - 1
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            target_cost = unique_costs[mid]

            if check(target_cost):
                ans = target_cost
                low = mid + 1
            else:
                high = mid - 1

        return ans