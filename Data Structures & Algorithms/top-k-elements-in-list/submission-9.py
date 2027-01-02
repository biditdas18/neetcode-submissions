class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        count = {}
        freq = [[] for i in range(len(nums) + 1)]


        for n in nums:
            count[n] = 1 + count.get(n,0)

        for key, vals in count.items():
            freq[vals].append(key)
        
        for buckets in range(len(freq) - 1, 0, -1):
            for items in freq[buckets]:
                res.append(items)

                if len(res) == k:
                    return res