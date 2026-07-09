

class Solution:
    def countSpecialCharacters(self, word: str) -> int:
        last_lowercase = {}
        first_uppercase = {}

        for index, char in enumerate(word):
            if char.islower():
                last_lowercase[char] = index
            elif char.isupper():
                if char not in first_uppercase:
                    first_uppercase[char] = index

        special_count = 0

        for char, last_low_idx in last_lowercase.items():
            upper_char = char.upper()

            if upper_char in first_uppercase:
                if last_low_idx < first_uppercase[upper_char]:
                    special_count += 1

        return special_count