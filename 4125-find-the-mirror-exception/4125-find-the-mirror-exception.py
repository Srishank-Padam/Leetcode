class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen = set(nums)

        def mirror(x):
            res = 0
            while x > 0:
                r = x % 10
                res = res * 10 + r
                x = x // 10
            return res

        for i in seen:
            if mirror(i) in seen:
                continue
            else:
                return i 
        
        return -1
