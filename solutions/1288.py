from typing import List

class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))

        remaining_count = 0
        current_max_right = 0

        for start, end in intervals:
            if end > current_max_right:
                remaining_count += 1
                current_max_right = end

        return remaining_count