class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        L = min(nums)
        R = max(nums)
        numSet = set(nums)
        
        if L >= 2:
            return 1
        if R <= -1:
            return 1
        for i in range(L, R + 1):
            if i not in numSet and i != 0 and i > 0:
                return i
            if i == R:
                return R + 1 
        