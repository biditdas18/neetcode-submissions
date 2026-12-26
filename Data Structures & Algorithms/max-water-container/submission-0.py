class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        area = float("-inf")

        while L < R:
            temp = (R - L) * min(heights[L], heights[R])
            area = max(temp,area)

            if heights[L] < heights[R]:
                L += 1
            else:
                R -= 1
        return area
        