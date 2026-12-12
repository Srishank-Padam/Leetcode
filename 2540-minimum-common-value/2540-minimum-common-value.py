class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        # seen = {}
        # for x in nums1:
        #     seen[x] = 1

        # for x in nums2:
        #     if x in seen:
        #         return x

        i,j = 0, 0

        while i < len(nums1) and j < len(nums2):
            if nums1[i] == nums2[j]:
                return nums1[i]
            if nums1[i] < nums2[j]:
                i += 1
            else:
                j += 1
        
        return -1