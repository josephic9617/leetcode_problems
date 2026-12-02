

class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        ones_indices = [i for i, char in enumerate(s) if char == '1']

        if len(ones_indices) < k:
            return ""

        min_len = float('inf')
        result = ""

        for i in range(len(ones_indices) - k + 1):
            start = ones_indices[i]
            end = ones_indices[i + k - 1]

            sub = s[start : end + 1]
            curr_len = len(sub)

            if curr_len < min_len:
                min_len = curr_len
                result = sub
            elif curr_len == min_len and sub < result:
                result = sub

        return result