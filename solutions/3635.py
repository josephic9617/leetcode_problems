


class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        best_land_finish = float('inf')
        for start, dur in zip(landStartTime, landDuration):
            best_land_finish = min(best_land_finish, start + dur)

        plan_A = float('inf')
        for start, dur in zip(waterStartTime, waterDuration):
            current_finish = max(best_land_finish, start) + dur
            plan_A = min(plan_A, current_finish)

        best_water_finish = float('inf')
        for start, dur in zip(waterStartTime, waterDuration):
            best_water_finish = min(best_water_finish, start + dur)

        plan_B = float('inf')
        for start, dur in zip(landStartTime, landDuration):
            current_finish = max(best_water_finish, start) + dur
            plan_B = min(plan_B, current_finish)

        return min(plan_A, plan_B)

