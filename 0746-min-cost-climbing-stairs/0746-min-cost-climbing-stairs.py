class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        #in: array of costs
        # out: min cost to reach top

        prev = cost[0]
        curr = cost[1]
        n = len(cost)

        if n == 0:
            return prev
        elif n == 1:
            return curr
        else:
            for i in range(2, n+1):
                num = min(prev, curr)
                if i < n:
                    num += cost[i]
                prev, curr = curr, num
        
            return num




        