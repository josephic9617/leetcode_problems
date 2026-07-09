class Solution:
    def maximumTotalValue(self, nums: list[int], k: int) -> int:
        n = len(nums)
        
        def get_sum(stack, target_idx):
            if target_idx < 0: return 0
            low, high = 0, len(stack) - 1
            while low <= high:
                mid = (low + high) // 2
                if stack[mid][0] <= target_idx <= stack[mid][1]:
                    ans = stack[mid-1][3] if mid > 0 else 0
                    ans += (target_idx - stack[mid][0] + 1) * stack[mid][2]
                    return ans
                elif target_idx < stack[mid][0]:
                    high = mid - 1
                else:
                    low = mid + 1
            return 0

        def count_subarrays(target_val):
            count = 0
            max_q, min_q = [], []
            left = 0
            for right in range(n):
                while max_q and nums[max_q[-1]] <= nums[right]: max_q.pop()
                max_q.append(right)
                while min_q and nums[min_q[-1]] >= nums[right]: min_q.pop()
                min_q.append(right)
                
                while left <= right and nums[max_q[0]] - nums[min_q[0]] >= target_val:
                    if max_q[0] == left: max_q.pop(0)
                    if min_q[0] == left: min_q.pop(0)
                    left += 1
                count += left
            return count

        low, high = 0, max(nums) - min(nums)
        best_X = 0
        while low <= high:
            mid = (low + high) // 2
            if count_subarrays(mid) >= k:
                best_X = mid
                low = mid + 1
            else:
                high = mid - 1

        total_sum = 0
        count = 0
        max_q, min_q = [], []
        max_stack, min_stack = [], []
        left = 0
        
        for right in range(n):
            while max_q and nums[max_q[-1]] <= nums[right]: max_q.pop()
            max_q.append(right)
            while min_q and nums[min_q[-1]] >= nums[right]: min_q.pop()
            min_q.append(right)
            
            curr_start = right
            while max_stack and max_stack[-1][2] <= nums[right]:
                popped = max_stack.pop()
                curr_start = popped[0]
            prev_sum = max_stack[-1][3] if max_stack else 0
            new_sum = prev_sum + (right - curr_start + 1) * nums[right]
            max_stack.append((curr_start, right, nums[right], new_sum))
            
            curr_start = right
            while min_stack and min_stack[-1][2] >= nums[right]:
                popped = min_stack.pop()
                curr_start = popped[0]
            prev_sum = min_stack[-1][3] if min_stack else 0
            new_sum = prev_sum + (right - curr_start + 1) * nums[right]
            min_stack.append((curr_start, right, nums[right], new_sum))
            
            while left <= right and nums[max_q[0]] - nums[min_q[0]] > best_X:
                if max_q[0] == left: max_q.pop(0)
                if min_q[0] == left: min_q.pop(0)
                left += 1
            
            if left > 0:
                count += left
                total_sum += get_sum(max_stack, left - 1) - get_sum(min_stack, left - 1)
                
        if count < k:
            total_sum += (k - count) * best_X
            
        return total_sum