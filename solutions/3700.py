class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        k = r - l + 1

        if n == 1:
            return k % MOD

        def mat_mul(A, B):
            B_T = list(zip(*B))
            C = [[0] * k for _ in range(k)]
            for i in range(k):
                row_A = A[i]
                for j in range(k):
                    C[i][j] = sum(x * y for x, y in zip(row_A, B_T[j])) % MOD

            return C

        def mat_pow(M, p):
            res = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
            base = M
            while p > 0:
                if p % 2 == 1:
                    res = mat_mul(res, base)
                base = mat_mul(base, base)
                p //= 2

            return res

        p = n - 2
        m = p // 2

        X = [[min(v, w) for w in range(k)] for v in range(k)]
        X_m = mat_pow(X, m)

        Y_m = [[0] * k for _ in range(k)]
        for v in range(k):
            for w in range(k):
                Y_m[v][w] = X_m[k - 1 - v][k - 1 - w]

        INC_2 = [v for v in range(k)]
        DEC_2 = [k - 1 - v for v in range(k)]

        if p % 2 == 0:
            inc_n = [sum(X_m[i][j] * INC_2[j] for j in range(k)) % MOD for i in range(k)]
            dec_n = [sum(Y_m[i][j] * DEC_2[j] for j in range(k)) % MOD for i in range(k)]
        else:
            V_temp1 = [0] * k
            s1 = 0
            for v in range(k):
                V_temp1[v] = s1
                s1 = (s1 + DEC_2[v]) % MOD

            V_temp2 = [0] * k
            s2 = 0
            for v in range(k - 1, -1, -1):
                V_temp2[v] = s2
                s2 = (s2 + INC_2[v]) % MOD

            inc_n = [sum(X_m[i][j] * V_temp1[j] for j in range(k)) % MOD for i in range(k)]
            dec_n = [sum(Y_m[i][j] * V_temp2[j] for j in range(k)) % MOD for i in range(k)]

        return (sum(inc_n) + sum(dec_n)) % MOD