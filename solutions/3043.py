

class Solution:
    def longestCommonPrefix(self, arr1: list[int], arr2: list[int]) -> int:
        prefixes = set()

        for num in arr1:
            num_str = str(num)
            for i in range(1, len(num_str) + 1):
                prefixes.add(num_str[:i])

        max_length = 0

        for num in arr2:
            num_str = str(num)
            for i in range(1, len(num_str) + 1):
                current_prefix = num_str[:i]

                if current_prefix in prefixes:
                    max_length = max(max_length, len(current_prefix))
                else:
                    break

        return max_length