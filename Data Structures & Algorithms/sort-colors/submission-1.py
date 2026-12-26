class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        hashmap = {}
        count = 0
        for num in nums:
            if num == 0:
                hashmap[0] = 1 + hashmap.get(0,0)
            if num == 1:
                hashmap[1] = 1 + hashmap.get(1,0)
            if num == 2:
                hashmap[2] = 1 + hashmap.get(2,0)
        
        nums[:] = [0] * hashmap.get(0,0) + [1] * hashmap.get(1,0) + [2] * hashmap.get(2,0)
        return nums



    
        