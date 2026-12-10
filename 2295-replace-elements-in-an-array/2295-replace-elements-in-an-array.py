class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # for i, j in operations:
        #     nums[nums.index(i)] = j
        
        # return nums
        pos = {}
        for i,x in enumerate(nums):
            pos[x] = i
        
        for i, j in operations:
            index = pos[i]
            nums[index] = j
            pos.pop(i)
            pos[j] = index
        return nums
