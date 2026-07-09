from typing import List

class FenwickTree:
    def __init__(self, size: int):
        self.tree = [0] * (size + 1)
        self.size = size

    def update(self, i: int, delta: int):
        while i <= self.size:
            self.tree[i] += delta
            i += i & (-i)

    def query(self, i: int) -> int:
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & (-i)
        return total

class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        n = len(nums)

        offset = n + 1
        bit = FenwickTree(2 * n + 2)

        bit.update(0 + offset, 1)

        current_sum = 0
        total_subarrays = 0

        for num in nums:
            current_sum += 1 if num == target else -1

            count = bit.query(current_sum + offset - 1)
            total_subarrays += count

            bit.update(current_sum + offset, 1)

        return total_subarrays