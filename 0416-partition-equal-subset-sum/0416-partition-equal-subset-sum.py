class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)
        if s % 2 != 0:
            return False
        
        target = sum(nums) // 2

        dp = [False] * (target+1)
        dp[0] = True


        for num in nums:
            for s in range(target, 0, -1):
                if num == target:
                    dp[s] = True
                if num <= s:
                    dp[s] = dp[s-num] or dp[s]
        return dp[target]
         








            

        