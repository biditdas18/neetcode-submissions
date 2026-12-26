import random

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.quickSort(nums,0, len(nums) - 1)
        return nums
    
    def quickSort(self, arr, low, high):
        while low < high:
            piv = self.partition(arr, low, high)
            if low - piv < high - piv:
                self.quickSort(arr, low, piv - 1)
                low = piv + 1
            else:
                self.quickSort(arr, piv + 1, high)
                high = piv - 1
    
    def partition(self, arr, low, high):
        pivot_index = random.randint(low, high)
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        pivot = arr[high]

        i = low

        for j in range(low,high):
            if arr[j] <= pivot:
                arr[i],arr[j] = arr[j],arr[i]
                i += 1
        
        arr[i], arr[high] = arr[high], arr[i]
        return i
        