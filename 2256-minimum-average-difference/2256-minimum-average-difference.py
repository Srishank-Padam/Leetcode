class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        sumfront, sumend, ans, res, n = 0, sum(nums), float('inf'), 0, len(nums)

        for i in range(n):
            sumfront += nums[i]
            sumend -= nums[i]

            avg1 = sumend // (n-i-1) if i != n-1 else 0
            avg2 = sumfront // (i+1)
            avgdiff = abs(avg1 - avg2)
            if ans > avgdiff:
                ans = avgdiff
                res = i
        
        return res