class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        area = 0
        L, R = 0, len(heights) - 1

        while L < R:
            length = R - L
            width = heights[L] if heights[L] <= heights[R] else heights[R]
            area = length * width
            result = max(area, result)
            if heights[L] <= heights[R]:
                L = L + 1
            else: 
                R = R - 1
        return result
        