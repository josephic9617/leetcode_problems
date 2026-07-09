class Solution:
    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        restrictions.append([1, 0])
        restrictions.append([n, n - 1])

        restrictions.sort()

        m = len(restrictions)

        for i in range(m - 1):
            id1, h1 = restrictions[i]
            id2, h2 = restrictions[i + 1]
            restrictions[i + 1][1] = min(h2, h1 + (id2 - id1))

        for i in range(m - 1, 0, -1):
            id2, h2 = restrictions[i]
            id1, h1 = restrictions[i - 1]
            restrictions[i - 1][1] = min(h1, h2 + (id2 - id1))

        max_ans = 0
        for i in range(m - 1):
            id1, h1 = restrictions[i]
            id2, h2 = restrictions[i + 1]

            current_max = (h1 + h2 + (id2 - id1)) // 2
            max_ans = max(max_ans, current_max)

        return max_ans