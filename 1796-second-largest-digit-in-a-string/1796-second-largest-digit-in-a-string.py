class Solution:
    def secondHighest(self, s: str) -> int:
        max1 = float('-inf')
        max2 = float('-inf')

        for i in s:
            if i.isnumeric():
                if int(i) > max1:
                    max2 = max1
                    max1 = int(i)
                elif int(i) < max1 and int(i) > max2:
                    max2 = int(i)

        return max2 if max2 != float('-inf') else -1
