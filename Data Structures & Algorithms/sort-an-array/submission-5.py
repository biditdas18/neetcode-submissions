import random

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.quickSort(nums, 0, len(nums) - 1)
        return nums
    
    def quickSort(self, arr, low, high):
        if low < high:
            piv = self.partition(arr, low, high)
            self.quickSort(arr, low, piv - 1)
            self.quickSort(arr, piv + 1, high)
    
    def partition(self, arr, low, high):
        pivot = random.randint(low,high)
        arr[pivot], arr[high] = arr[high], arr[pivot]
        i = low
        j = 0

        for j in range(low,high):
            if arr[j] < arr[high]:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
            j += 1

        arr[i], arr[high] = arr[high], arr[i]
        return i 
        