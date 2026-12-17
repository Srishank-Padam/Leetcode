class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # for i in range(0,len(nums)+1):
        #     if i not in nums:
        #         return i
        n = len(nums)
        ans = 0
        for i in range(n+1):
            ans ^= i
        for num in nums:
            ans ^= num
        
        return ans