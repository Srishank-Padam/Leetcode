class Solution:
    def countHillValley(self, nums: list[int]) -> int:
        count = 0
        left = 0
        for i in range(1, len(nums)-1):
            if nums[i] != nums[i+1]:
                if ((nums[left] < nums[i] and nums[i+1] < nums[i]) or (nums[left] > nums[i] and nums[i+1] > nums[i])):
                    count += 1
                
                left = i
            
        return count
            