class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:
        # does not work for large inputs conversion
        # nums = "".join(map(str,num))
        # res = int(nums) + k

        # return [int(d) for d in str(res)]

        res = []

        i = len(num) - 1
        j = len(str(k))-1
        carry = 0

        while i >= 0 or j >= 0 or carry:
            a = num[i] if i >= 0 else 0
            b = str(k)[j] if j >= 0 else 0
            total = a + int(b) + carry

            res.append(total % 10)
            carry = total // 10
            i -= 1
            j -= 1
        
        if carry:
            res.append(carry)
        
        return res[::-1]
        

