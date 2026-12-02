import math
from typing import List

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1

        max_possible_lcm = 2520

        for i in range(n):
            curr_prod = 1
            curr_gcd = 0
            curr_lcm = 1

            for j in range(i, n):
                curr_prod *= nums[j]
                curr_gcd = math.gcd(curr_gcd, nums[j])
                curr_lcm = math.lcm(curr_lcm, nums[j])

                if curr_prod == curr_lcm * curr_gcd:
                    ans = max(ans, j - i + 1)

                if curr_prod > max_possible_lcm * 10:
                    break

        return ans