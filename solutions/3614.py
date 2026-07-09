class Solution:
    def processStr(self, s: str, k: int) -> str:
        n = len(s)
        lengths = [0] * (n + 1)

        for i, char in enumerate(s):
            if char.islower():
                lengths[i + 1] = lengths[i] + 1
            elif char == '*':
                lengths[i + 1] = max(0, lengths[i] - 1)
            elif char == '#':
                lengths[i + 1] = lengths[i] * 2
            elif char == '%':
                lengths[i + 1] = lengths[i]

        if k >= lengths[n] or k < 0:
            return '.'

        for i in range(n - 1, -1, -1):
            char = s[i]

            if char.islower():
                if k == lengths[i]:
                    return char

            elif char == '*':
                pass

            elif char == '#':
                if k >= lengths[i]:
                    k -= lengths[i]

            elif char == '%':
                k = lengths[i] - 1 - k

        return '.'