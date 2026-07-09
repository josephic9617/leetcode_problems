import bisect

class SegmentTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (4 * n)

    def update(self, node, start, end, idx, val):
        if start == end:
            self.tree[node] = val
            return
        mid = (start + end) // 2
        if start <= idx <= mid:
            self.update(2 * node, start, mid, idx, val)
        else:
            self.update(2 * node + 1, mid + 1, end, idx, val)
        self.tree[node] = max(self.tree[2 * node], self.tree[2 * node + 1])

    def query(self, node, start, end, l, r):
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        mid = (start + end) // 2
        p1 = self.query(2 * node, start, mid, l, r)
        p2 = self.query(2 * node + 1, mid + 1, end, l, r)
        return max(p1, p2)

class Solution:
    def getResults(self, queries: List[List[int]]) -> List[bool]:
        max_x = 0
        for q in queries:
            max_x = max(max_x, q[1])

        obstacles = [0, max_x + 1]
        tree = SegmentTree(max_x + 2)

        tree.update(1, 0, max_x + 1, max_x + 1, max_x + 1)

        results = []

        for q in queries:
            if q[0] == 1:
                x = q[1]
                idx = bisect.bisect_left(obstacles, x)
                left_obs = obstacles[idx - 1]
                right_obs = obstacles[idx]

                obstacles.insert(idx, x)

                tree.update(1, 0, max_x + 1, x, x - left_obs)
                tree.update(1, 0, max_x + 1, right_obs, right_obs - x)

            elif q[0] == 2:
                x = q[1]
                sz = q[2]

                idx = bisect.bisect_left(obstacles, x)
                left_obs = obstacles[idx - 1]

                max_gap = x - left_obs

                if left_obs > 0:
                    max_gap = max(max_gap, tree.query(1, 0, max_x + 1, 0, left_obs))

                results.append(max_gap >= sz)

        return results