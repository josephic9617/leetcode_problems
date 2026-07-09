


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        total_waviness = 0

        for num in range(num1, num2 + 1):
            s = str(num)
            n = len(s)

            if n < 3:
                continue

            for i in range(1, n - 1):
                current = int(s[i])
                left = int(s[i - 1])
                right = int(s[i + 1])

                if left < current > right:
                    total_waviness += 1
                elif left > current < right:
                    total_waviness += 1

        return total_waviness
