from collections import deque
from typing import List

class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        ops = 0
        r = n - 1
        dq = deque()

        for l in range(n - 1, -1, -1):
            val = nums[l]
            cnt = 1

            while dq and dq[0][0] < val:
                prev_val, prev_cnt = dq.popleft()
                ops += (val - prev_val) * prev_cnt
                cnt += prev_cnt

            dq.appendleft((val, cnt))

            while ops > k:
                right_val, right_cnt = dq[-1]
                ops -= (right_val - nums[r])

                if right_cnt == 1:
                    dq.pop()
                else:
                    dq[-1] = (right_val, right_cnt - 1)

                r -= 1

            ans += (r - l + 1)

        return ans