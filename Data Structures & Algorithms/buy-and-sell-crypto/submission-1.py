class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = 0
        maxP = float("-inf")

        for R in range(len(prices)):
            if prices[R] >= prices[L]:
                maxP = max(maxP, prices[R] - prices[L])
            else:
                L = R
            # R += 1
        return maxP
        