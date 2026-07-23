from math import gcd
from typing import List

class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        MOD = 10**9 + 7

        dp = {(0, 0): 1}

        for x in nums:
            next_dp = dp.copy()

            for (g1, g2), count in dp.items():
                new_g1 = x if g1 == 0 else gcd(g1, x)
                state1 = (new_g1, g2)
                next_dp[state1] = (next_dp.get(state1, 0) + count) % MOD

                new_g2 = x if g2 == 0 else gcd(g2, x)
                state2 = (g1, new_g2)
                next_dp[state2] = (next_dp.get(state2, 0) + count) % MOD

            dp = next_dp

        ans = 0
        for (g1, g2), count in dp.items():
            if g1 > 0 and g1 == g2:
                ans = (ans + count) % MOD

        return ans