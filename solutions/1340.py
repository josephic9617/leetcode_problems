


class Solution:
    def maxJumps(arr, d):
        n = len(arr)
        memo = {}

        def dfs(i):
            if i in memo:
                return memo[i]

            max_steps = 1

            for x in range(1, d + 1):
                next_idx = i + x
                if next_idx >= n:
                    break
                if arr[i] <= arr[next_idx]:
                    break
                max_steps = max(max_steps, 1 + dfs(next_idx))

            for x in range(1, d + 1):
                next_idx = i - x
                if next_idx < 0:
                    break
                if arr[i] <= arr[next_idx]:
                    break
                max_steps = max(max_steps, 1 + dfs(next_idx))

            memo[i] = max_steps
            return max_steps

        ans = 0
        for i in range(n):
            ans = max(ans, dfs(i))

        return ans