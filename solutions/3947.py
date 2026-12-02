from typing import List
from collections import Counter

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = Counter(f for f, _ in items)

        div_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] == 0:
                continue
            total_multiples = 0
            for mult in range(f, n + 1, f):
                total_multiples += freq[mult]
            div_count[f] = total_multiples - 1

        global_min_price = min(p for _, p in items)
        
        useful_items = []
        for f, p in items:
            if div_count[f] > 0 and p < 2 * global_min_price:
                useful_items.append((p, div_count[f]))

        useful_items.sort()

        pref_cnt = [0]
        pref_cost = [0]
        for p, cnt in useful_items:
            pref_cnt.append(pref_cnt[-1] + cnt)
            pref_cost.append(pref_cost[-1] + p * cnt)

        def can_achieve(target: int) -> bool:
            if target == 0:
                return True

            max_useful_needed = min(target // 2, pref_cnt[-1])

            lo, hi = 0, len(useful_items)
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if pref_cnt[mid] <= max_useful_needed:
                    lo = mid
                else:
                    hi = mid - 1
            
            cost = pref_cost[lo]
            taken_useful = pref_cnt[lo]

            rem_useful = max_useful_needed - taken_useful
            if rem_useful > 0:
                cost += rem_useful * useful_items[lo][0]
                taken_useful += rem_useful

            rem_items = target - 2 * taken_useful
            cost += rem_items * global_min_price
            
            return cost <= budget
            
        left, right = 0, budget // global_min_price * 2 + 1
        ans = 0
        while left <= right:
            mid = (left + right) // 2
            if can_achieve(mid):
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans