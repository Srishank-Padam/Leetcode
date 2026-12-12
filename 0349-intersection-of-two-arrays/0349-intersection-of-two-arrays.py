class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # res = []
        # set2 = set(nums2)
        # for i in set(nums1):
        #     if i in set2:
        #         res.append(i)
        
        # return res
        seen = {}
        res = []
        for x in nums1:
            # if x not in seen:
                seen[x] = 1
        
        for i in nums2:
            if i in seen and seen[i] == 1:
                res.append(i)
                seen[i] = 0
        
        return res