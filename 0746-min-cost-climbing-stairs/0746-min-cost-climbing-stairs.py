class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        #in: array of costs
        # out: min cost to reach top

        memo = {0: cost[0], 1: cost[1]}
        n = len(cost)
        def dp(n):
            if n in memo:
                return memo[n]
            else:
                for i in range(2, n+1):
                    num = min(memo[i-1], memo[i-2])
                    if i < n:
                        num += cost[i]
                    memo[i] = num
                return num
            
        return dp(n)




        