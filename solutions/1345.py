


from collections import deque, defaultdict

class Solution:
    def minJumps(self, arr: List[int]) -> int:
        n = len(arr)
        if n <= 1:
            return 0

        graph = defaultdict(list)
        for i, val in enumerate(arr):
            graph[val].append(i)

        queue = deque([(0, 0)])
        visited = {0}

        while queue:
            idx, steps = queue.popleft()

            if idx == n - 1:
                return steps

            val = arr[idx]

            neighbours = []

            if idx + 1 < n:
                neighbours.append(idx + 1)
            if idx - 1 >= 0:
                neighbours.append(idx - 1)
            if val in graph:
                neighbours.extend(graph[val])
                del graph[val]

            for neighbour in neighbours:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, steps + 1))

        return -1