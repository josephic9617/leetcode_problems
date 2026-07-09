

class Solution:
    def maximumTotalValue(self, nums: List[int], k: int) -> int:
        max_val = max(nums)
        min_val = min(nums)

        return (max_val - min_val) * k