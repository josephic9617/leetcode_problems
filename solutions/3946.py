from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        gain = [1] * n
        for i in range(n):
            factor_i = items[i][0]
            for j in range(n):
                if i != j and items[j][0] % factor_i == 0:
                    gain[i] += 1

        dp = [0] * (budget + 1)

        for i in range(n):
            price = items[i][1]
            value = gain[i]
            if price <= budget:
                for b in range(budget, price - 1, -1):
                    if dp[b - price] + value > dp[b]:
                        dp[b] = dp[b - price] + value

        for i in range(n):
            price = items[i][1]
            if price <= budget:
                for b in range(price, budget + 1):
                    if dp[b - price] + 1 > dp[b]:
                        dp[b] = dp[b - price] + 1

        return max(dp)
