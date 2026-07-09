


class Solution:
    def minElement(self, nums: List[int]) -> int:
        min_val = float('inf')

        for num in nums:
            current_sum = 0
            while num > 0:
                current_sum += num % 10
                num //= 10

            if current_sum < min_val:
                min_val = current_sum

        return min_val