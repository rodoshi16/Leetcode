class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(i, current):
            if i == len(nums):
                res.append(current[:])
                return 
        
            #pick the ele
            current.append(nums[i])
            backtrack(i+1, current)

            current.pop()
            backtrack(i+1, current)
    
        backtrack(0, [])
        return res

#time complexity: b**(h): (2^n)*n
#space: 0(n*2^(n))