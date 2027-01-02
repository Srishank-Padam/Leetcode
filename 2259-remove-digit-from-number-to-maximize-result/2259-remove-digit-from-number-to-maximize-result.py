class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        # curr = 0
        # maxi = 0
        # for i in range(len(number)):
        #     if number[i] == digit:
        #         curr = int(number[:i] + number[i+1::])
        #         maxi = max(curr, maxi)
        
        # return str(maxi)
        last_idx = -1
        for i in range(len(number)):
            if number[i] == digit:
                last_idx = i
                if i + 1 < len(number) and number[i] < number[i + 1]:
                    return number[:i] + number[i+1:]
        
        return number[:last_idx] + number[last_idx+1:]
