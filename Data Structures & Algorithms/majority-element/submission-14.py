class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        majority = None

        for n in nums:
            if count == 0:
                majority = n
            count += 1 if n == majority else -1
        return majority
        