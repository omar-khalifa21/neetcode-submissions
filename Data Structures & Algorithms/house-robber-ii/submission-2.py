class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def roblinear(houses):
            prev2, prev1 = 0, 0

            for money in houses:
                curr = max(prev1, prev2 + money)
                prev2 = prev1
                prev1 = curr

            return prev1

        return max(
            roblinear(nums[:-1]),
            roblinear(nums[1:])
        )