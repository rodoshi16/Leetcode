import math
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
       #input: int arr, amount
       #target: amount, subset of coins
       # infinite amount of each coin - unbounded knapsack

       # [1,2,5], a = 11

        dp = [math.inf] * (amount + 1)
        dp[0] = 0

        for s in range(1, amount+1):
            for num in coins:
                if num < s:
                  dp[s] = min(dp[s], dp[s-num] + dp[num])
                elif num == s:
                    dp[s] = 1
        if dp[amount] == math.inf:
            return -1
        return dp[amount]
        

        