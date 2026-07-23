from typing import List
import bisect

class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        sorted_nodes = sorted([(nums[i], i) for i in range(n)])
        sorted_vals = [val for val, _ in sorted_nodes]

        pos = [0] * n
        for idx, (_, orig_idx) in enumerate(sorted_nodes):
            pos[orig_idx] = idx

        LOGN = 18
        up = [[0] * n for _ in range(LOGN)]

        for i in range(n):
            j = bisect.bisect_right(sorted_vals, sorted_vals[i] + maxDiff) - 1
            up[0][i] = j

        for k in range(1, LOGN):
            for i in range(n):
                up[k][i] = up[k-1][up[k-1][i]]

        ans = []
        for u, v in queries:
            if u == v:
                ans.append(0)
                continue

            p_u = pos[u]
            p_v = pos[v]

            if p_u > p_v:
                p_u, p_v = p_v, p_u

            if up[LOGN-1][p_u] < p_v:
                ans.append(-1)
                continue

            steps = 0
            for k in range(LOGN - 1, -1, -1):
                if up[k][p_u] < p_v:
                    steps += (1 << k)
                    p_u = up[k][p_u]

            ans.append(steps + 1)

        return ans

