class Solution: 
    def climbStairs(self, n: int) -> int:
        prev = 1
        curr = 2

        if n == 1:
            return prev
        elif n == 2:
            return curr
        else:

            for i in range(3, n+1):
                num = prev + curr
                prev, curr = curr, num
            return curr
        

        

    