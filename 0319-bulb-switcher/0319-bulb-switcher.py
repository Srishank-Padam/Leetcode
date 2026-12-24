class Solution:
    def bulbSwitch(self, n: int) -> int:
        # if n <= 1:
        #     return n
        # bulb = [False] * (n+1)
        # for i in range(1, n+1):
        #     for j in range(i, n+1, i):
        #         bulb[j] = not bulb[j]
        
        # return sum(bulb)
        return floor(sqrt(n))