from collections import Counter

class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        counts = Counter(nums)
        max_len = 1

        if 1 in counts:
            c1 = counts[1]
            if c1 % 2 == 0:
                max_len = max(max_len, c1 - 1)
            else:
                max_len = max(max_len, c1)

        for x in counts:
            if x == 1:
                continue

            current_len = 0
            current = x

            while current in counts:
                if counts[current] >= 2:
                    current_len += 2
                    current = current ** 2
                else:
                    current_len += 1
                    break
            else:
                current_len -= 1

            max_len = max(max_len, current_len)

        return max_len