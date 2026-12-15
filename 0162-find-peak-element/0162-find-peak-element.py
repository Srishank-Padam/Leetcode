class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        peak = 0
        if len(nums) == 1 or nums[0] > nums[1]:
            peak = 0
        elif nums[-1] > nums[-2]:
            peak = len(nums)-1
        for i in range(1, len(nums)-1):
            if nums[i-1] < nums[i] and nums[i] > nums[i+1]:
                peak = i
        
        return peak
        