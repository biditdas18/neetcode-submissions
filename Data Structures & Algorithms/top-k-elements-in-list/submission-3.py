class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = [[] for _ in range(len(nums) + 1)]
        count = {}

        for i in nums:
            count[i] = 1 + count.get(i,0)
        
        for key,v in count.items():
            freq[v].append(key)
        
        for j in range(len(freq)- 1, 0,-1):
            for l in freq[j]:
                if k == 0:
                    break
                res.append(l)
                k -= 1
        return res