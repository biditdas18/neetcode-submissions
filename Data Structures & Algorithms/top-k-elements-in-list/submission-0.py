class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num,0)
        
        li = []
        for num, freq in count.items():
            li.append([freq, num])

        li.sort()

        res = []
        for i in range(k):
            res.append(li.pop()[1])
        
        return res


            
        