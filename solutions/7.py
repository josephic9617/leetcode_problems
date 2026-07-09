

class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT = -2147483648
        MAX_INT = 2147483647

        sign = 1 if x >= 0 else -1
        res = 0
        x = abs(x)

        while x != 0:
            pop = x % 10
            x //= 10

            res = (res * 10) + pop

        res *= sign

        if res < MIN_INT or res > MAX_INT:
            return 0


        return res