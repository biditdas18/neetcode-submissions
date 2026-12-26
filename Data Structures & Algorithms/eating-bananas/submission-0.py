import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L, R = 1, max(piles)
        while L <= R:
            m = (L + R)//2
            if self.eatingtime(piles, h, k= m) > h:
                L = m + 1
            elif self.eatingtime(piles, h, k= m) <= h:
                res = m
                R = m - 1
           
        return res
            

    def eatingtime(self, piles: List[int], h: int, k: int):
        time = 0
        for n in piles:
            time += math.ceil(n/k)
        return time
         


        