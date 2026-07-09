from functools import lru_cache

class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        
        def solve_correct(N: int) -> int:
            if N < 100:
                return 0
            
            s = str(N)
            length = len(s)

            @lru_cache(None)
            def dp(idx, prev2, prev1, is_limit, is_started):
                if idx == length:
                    return 0, 1 if is_started else 0

                total_waviness = 0
                total_count = 0
                up = int(s[idx]) if is_limit else 9

                for digit in range(up + 1):
                    next_limit = is_limit and (digit == up)

                    if not is_started:
                        if digit == 0:
                            wav, cnt = dp(idx + 1, -1, -1, next_limit, False)
                        else:
                            wav, cnt = dp(idx + 1, -1, digit, next_limit, True)
                        total_waviness += wav
                        total_count += cnt
                    else:
                        added_waviness = 0
                        if prev2 != -1:
                            if (prev1 > prev2 and prev1 > digit) or (prev1 < prev2 and prev1 < digit):
                                added_waviness = 1

                        sub_waviness, sub_count = dp(idx + 1, prev1, digit, next_limit, True)

                        total_waviness += sub_waviness + (added_waviness * sub_count)
                        total_count += sub_count

                return total_waviness, total_count

            return dp(0, -1, -1, True, False)[0]

        return solve_correct(num2) - solve_correct(num1 - 1)