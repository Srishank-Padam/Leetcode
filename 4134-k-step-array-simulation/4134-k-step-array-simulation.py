class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        while k > 0:
            updated = nums.copy()
            for i in range(len(nums)):
                a = i > 0 and nums[i] > nums[i-1]
                b = i < len(nums)-1 and nums[i] <= nums[i+1]

                if a:
                    updated[i] += 1
                if b:
                    updated[i] -= 1
            k -= 1
            nums = updated 

        return nums

