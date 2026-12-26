class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}

        for n in nums:
            if n not in hashmap:
                hashmap[n] = 1 + hashmap.get(n,0)
            else:
                return True
        return False
        