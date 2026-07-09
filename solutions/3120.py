


class Solution:
    def countSpecialChars(self, word: str) -> int:
        unique_chars = set(word)
        special_count = 0

        import string
        for char in string.ascii_lowercase:
            if char in unique_chars and char.upper() in unique_chars:
                special_count += 1

        return special_count