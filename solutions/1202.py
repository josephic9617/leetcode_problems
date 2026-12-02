from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> None:
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if rank[root_a] < rank[root_b]:
                parent[root_a] = root_b
            elif rank[root_a] > rank[root_b]:
                parent[root_b] = root_a
            else:
                parent[root_b] = root_a
                rank[root_a] += 1

        for a, b in pairs:
            union(a, b)

        groups: dict[int, list[int]] = defaultdict(list)
        for idx in range(n):
            root = find(idx)
            groups[root].append(idx)

        result = list(s)

        for indices in groups.values():
            chars = sorted(result[i] for i in indices)
            for idx, ch in zip(indices, chars):
                result[idx] = ch

        return "".join(result)