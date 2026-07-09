from collections import deque
import math

class Solution:
    def assignEdgeWeights(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        n = len(edges) + 1

        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        LOG = math.ceil(math.log2(n)) + 1

        up = [[0] * LOG for _ in range(n + 1)]
        depth = [0] * (n + 1)

        queue = deque([1])
        visited = [False] * (n + 1)
        visited[1] = True

        while queue:
            curr = queue.popleft()
            for neighbor in adj[curr]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    depth[neighbor] = depth[curr] + 1
                    up[neighbor][0] = curr
                    queue.append(neighbor)

        for j in range(1, LOG):
            for v in range(1, n + 1):
                if up[v][j-1] != 0:
                    up[v][j] = up[up[v][j-1]][j-1]

        def get_lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u

            diff = depth[u] - depth[v]
            for j in range(LOG):
                if (diff >> j) & 1:
                    u = up[u][j]

            if u == v:
                return u

            for j in range(LOG - 1, -1, -1):
                if up[u][j] != up[v][j]:
                    u = up[u][j]
                    v = up[v][j]

            return up[u][0]

        ans = []
        for u, v in queries:
            if u == v:
                ans.append(0)
                continue

            lca = get_lca(u, v)
            k = depth[u] + depth[v] - 2 * depth[lca]

            ans.append(pow(2, k - 1, MOD))

        return ans