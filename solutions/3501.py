from typing import List
from bisect import bisect_right

class SparseTableMax:
    def __init__(self, arr: List[int]):
        n = len(arr)
        self.logs = [0] * (n + 1)
        for i in range(2, n + 1):
            self.logs[i] = self.logs[i // 2] + 1

        self.st = [arr]
        for j in range(1, self.logs[n] + 1):
            step = 1 << (j - 1)
            prev = self.st[-1]
            curr = [prev[i] if prev[i] > prev[i + step] else prev[i + step] for i in range(n - (1 << j) + 1)]
            self.st.append(curr)

    def query(self, l: int, r: int) -> int:
        if l > r: return -float('inf')
        j = self.logs[r - l + 1]
        row = self.st[j]
        return row[l] if row[l] > row[r - (1 << j) + 1] else row[r - (1 << j) + 1]

class SparseTableMin:
    def __init__(self, arr: List[int]):
        n = len(arr)
        self.logs = [0] * (n + 1)
        for i in range(2, n + 1):
            self.logs[i] = self.logs[i // 2] + 1

        self.st = [arr]
        for j in range(1, self.logs[n] + 1):
            step = 1 << (j - 1)
            prev = self.st[-1]
            curr = [prev[i] if prev[i] < prev[i + step] else prev[i + step] for i in range(n - (1 << j) + 1)]
            self.st.append(curr)

    def query(self, l: int, r: int) -> float:
        if l > r: return float('inf')
        j = self.logs[r - l + 1]
        row = self.st[j]
        return row[l] if row[l] < row[r - (1 << j) + 1] else row[r - (1 << j) + 1]

class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        total_ones = s.count('1')

        if n == 0:
            return [0] * len(queries)

        blocks = []
        start_idx = 0
        for i in range(1, n):
            if s[i] != s[i - 1]:
                blocks.append((s[start_idx], start_idx, i - 1, i - start_idx))
                start_idx = i
        blocks.append((s[start_idx], start_idx, n - 1, n - start_idx))

        m = len(blocks)
        chars = [b[0] for b in blocks]
        starts = [b[1] for b in blocks]
        ends = [b[2] for b in blocks]
        lengths = [b[3] for b in blocks]

        Z_len = [0] * m
        C_len = [float('inf')] * m
        Adj_sum = [0] * m

        for i in range(m):
            if chars[i] == '0':
                Z_len[i] = lengths[i]
            else:
                C_len[i] = lengths[i]
                left_z = lengths[i - 1] if i > 0 else 0
                right_z = lengths[i + 1] if i < m - 1 else 0
                Adj_sum[i] = left_z + right_z

        st_z = SparseTableMax(Z_len)
        st_c = SparseTableMin(C_len)
        st_adj = SparseTableMax(Adj_sum)

        ans = []
        for l, r in queries:
            S = bisect_right(starts, l) - 1
            E = bisect_right(starts, r) - 1

            if S == E:
                ans.append(total_ones)
                continue

            L_S = min(r, ends[S]) - l + 1
            L_E = r - max(l, starts[E]) + 1

            min_c = st_c.query(S + 1, E - 1)

            if min_c == float('inf'):
                ans.append(total_ones)
                continue

            Z_max = 0
            if chars[S] == '0':
                Z_max = L_S
            if chars[E] == '0':
                Z_max = max(Z_max, L_E)
            if S + 1 <= E - 1:
                Z_max = max(Z_max, st_z.query(S + 1, E - 1))

            max_adj = -1
            if E - S == 2:
                if chars[S + 1] == '1':
                    max_adj = max(max_adj, L_S + L_E)
            else:
                if chars[S + 1] == '1':
                    max_adj = max(max_adj, L_S + lengths[S + 2])
                if chars[E - 1] == '1':
                    max_adj = max(max_adj, lengths[E - 2] + L_E)
                if S + 2 <= E - 2:
                    max_adj = max(max_adj, st_adj.query(S + 2, E - 2))

            max_gain = max(max_adj, Z_max - min_c)
            ans.append(total_ones + max_gain)

        return ans