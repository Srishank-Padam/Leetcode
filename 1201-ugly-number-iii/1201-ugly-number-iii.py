from math import gcd
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x,y):
            return (x * y)// gcd(x,y)
        
        ab = lcm(a,b)
        bc = lcm(b,c)
        ca = lcm(c,a)
        abc = lcm(ab,c)

        low, high = 1, 2 * 10**9

        while low < high:
            mid = low + (high - low) // 2

            cnt = (mid//a + mid//b + mid//c - mid//ab - mid//bc - mid//ca + mid//abc)

            if cnt >= n:
                high = mid
            else:
                low = mid + 1

        return low 