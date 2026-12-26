class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = [[] for _ in range(len(nums) + 1)]
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num,0)
        
        for key, value in count.items():
            freq[value].append(key)

        for i in range(len(freq) - 1, 0, -1):
            for item in freq[i]:
                if len(res) == k:
                    break
                res.append(item)
        return res
        