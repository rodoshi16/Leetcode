import math
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
       #in: arr of coins
       #out: fewest coins

       # [1, 2, 5]
       #knapsack unbounded

        dp = [math.inf] * (amount+1)
        dp[0] = 0 

        for s in range(1, amount+1):
           for num in coins:
               if num <= s:
                   dp[s] = min(dp[s], 1 + dp[s-num])
        
        if dp[amount] == math.inf:
            return -1 
        return dp[amount]

        
           