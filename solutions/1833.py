from typing import List

class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        max_cost = max(costs)

        freq = [0] * (max_cost + 1)

        for cost in costs:
            freq[cost] += 1

        ice_cream_count = 0

        for price in range(1, max_cost + 1):
            if freq[price] > 0:
                count_to_buy = min(freq[price], coins // price)

                if count_to_buy == 0:
                    break

                ice_cream_count += count_to_buy
                coins -= count_to_buy * price

                if coins < price:
                    break

        return ice_cream_count