class Solution: 
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        elif n == 2:
            return 2

        prev = 1
        curr = 2

        for i in range(3, n+1):
            num = prev + curr
            prev, curr = curr, num
        return num
        

        

    