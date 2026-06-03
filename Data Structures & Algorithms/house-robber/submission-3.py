class Solution:
    def rob(self, nums: List[int]) -> int:
        
        k = len(nums)
        dp = [0]*k

        if k == 0:
            return 0
        elif k == 1:
            return nums[0]
        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])   

        for i in range(2,k):
            dp[i] = max(dp[i-1],dp[i-2]+nums[i])   

        return dp[k-1]     
        