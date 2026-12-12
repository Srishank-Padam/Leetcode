class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        i,j = 0, 1

        while j < len(nums):
            if nums[i] == nums[j]:
                i += 2
                j += 2
            
            else:
                return nums[i]
        
        return nums[-1]