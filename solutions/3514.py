class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        unique_nums = list(set(nums))
        n = len(unique_nums)

        ans = set(unique_nums)

        two_xor = set()


        for i in range(n):
            for j in range(i, n):
                two_xor.add(unique_nums[i] ^ unique_nums[j])

        for val in two_xor:
            for num in unique_nums:
                ans.add(val ^ num)

        return len(ans)