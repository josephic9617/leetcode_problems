from typing import List
from collections import Counter

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        freq = Counter(nums)
        if 1 in freq.values():
            return 1

        MOD1, MOD2 = 1_000_000_007, 1_000_000_009
        BASE1, BASE2 = 131_542_391, 265_443_576

        def has_unique_subarray(length: int) -> bool:
            pow1 = pow(BASE1, length - 1, MOD1)
            pow2 = pow(BASE2, length - 1, MOD2)

            h1, h2 = 0, 0
            for i in range(length):
                h1 = (h1 * BASE1 + nums[i]) % MOD1
                h2 = (h2 * BASE2 + nums[i]) % MOD2

            seen_counts = {(h1, h2): 1}

            for i in range(length, n):
                left_val = nums[i - length]
                right_val = nums[i]

                h1 = ((h1 - left_val * pow1) * BASE1 + right_val) % MOD1
                h2 = ((h2 - left_val * pow2) * BASE2 + right_val) % MOD2

                pair = (h1, h2)
                seen_counts[pair] = seen_counts.get(pair, 0) + 1

            return any(count == 1 for count in seen_counts.values())

        left, right = 2, n
        ans = n

        while left <= right:
            mid = (left + right) // 2
            if has_unique_subarray(mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans