class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        last = m + n - 1
        L, R = m - 1, n - 1

        while R >= 0:
            if L >= 0 and nums1[L] >= nums2[R]:
                nums1[last] = nums1[L]
                L -= 1
            else:
                nums1[last] = nums2[R]
                R -= 1
            last -= 1
        