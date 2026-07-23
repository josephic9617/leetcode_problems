from typing import List

class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        n = len(s)

        pow10 = [1] * (n + 1)
        for i in range(1, n + 1):
            pow10[i] = (pow10[i - 1] * 10) % MOD

        pref_sum = [0] * (n + 1)
        pref_cnt = [0] * (n + 1)
        pref_x = [0] * (n + 1)

        for i in range(n):
            digit = int(s[i])
            pref_sum[i + 1] = pref_sum[i] + digit

            if digit != 0:
                pref_cnt[i + 1] = pref_cnt[i] + 1
                pref_x[i + 1] = (pref_x[i] * 10 + digit) % MOD
            else:
                pref_cnt[i + 1] = pref_cnt[i]
                pref_x[i + 1] = pref_x[i]

        ans = []

        for l, r in queries:
            current_sum = pref_sum[r + 1] - pref_sum[l]

            cnt = pref_cnt[r + 1] - pref_cnt[l]

            if cnt == 0:
                ans.append(0)
            else:
                x = (pref_x[r + 1] - pref_x[l] * pow10[cnt]) % MOD

                res = (x * current_sum) % MOD
                ans.append(res)

        return ans