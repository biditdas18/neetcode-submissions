class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_nums = [1] * len(nums)
        postfix_nums = [1] * len(nums) 
        prefix, postfix = 1,1

        for i in range(len(nums)):
            if i == 0:
                prefix = 1
            else:
                prefix *= nums[i - 1]
            prefix_nums[i] = prefix
        
        for j in range(len(nums) - 1, -1, -1):
            if j == len(nums) - 1:
                postfix = 1
            else:
                postfix *= nums[j + 1]
            postfix_nums[j] = postfix
        
        return [item1 * item2 for item1, item2 in zip(prefix_nums, postfix_nums)]

        