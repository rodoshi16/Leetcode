class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)

        memo = {}
        if s % 2 != 0:
            return False
        target = s // 2

        def backtrack(i, sub, target):
            if sub == target:
                    return True
            elif i == len(nums):
                return False
            elif (i, sub) in memo:
                return memo[(i, sub)]

            memo[(i, sub)] = backtrack(i+1, sub + nums[i], target) or backtrack(i+1, sub, target)
            return memo[(i, sub)]
            
        return backtrack(0, 0, target)

