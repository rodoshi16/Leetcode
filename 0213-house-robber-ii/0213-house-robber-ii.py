class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        elif n == 2:
            return max(nums[1], nums[0])

        def rob1(nums):
            n = len(nums)
            if n == 0:
                return 0
            if n == 1:
                return nums[0]
            elif n == 2:
                return max(nums[1], nums[0])
            else:
                prev = nums[0]
                curr = max(nums[1], nums[0])
                for i in range(2, n):
                    num = max(curr, prev + nums[i])
                    prev, curr = curr, num
                return curr
        
        return max(rob1(nums[1:]), rob1(nums[:-1]))




        