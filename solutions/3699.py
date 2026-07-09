class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        k = r - l + 1

        if k <= 0:
            return 0

        if n == 1:
            return k % MOD

        if k == 1 and n > 1:
            return 0

        dp_up = [0] * (k + 1)
        dp_down = [0] * (k + 1)

        for j in range(1, k + 1):
            dp_up[j] = (j - 1) % MOD
            dp_down[j] = (k - j) % MOD

        for i in range(3, n + 1):
            new_dp_up = [0] * (k + 1)
            new_dp_down = [0] * (k + 1)

            pref = [0] * (k + 2)
            for j in range(1, k + 1):
                pref[j] = (pref[j - 1] + dp_down[j]) % MOD

            suff = [0] * (k + 2)
            for j in range(k, 0, -1):
                suff[j] = (suff[j + 1] + dp_up[j]) % MOD

            for j in range(1, k + 1):
                new_dp_up[j] = pref[j - 1]
                new_dp_down[j] = suff[j + 1]

            dp_up = new_dp_up
            dp_down = new_dp_down

        total = 0
        for j in range(1, k + 1):
            total = (total + dp_up[j] + dp_down[j]) % MOD

        return total
