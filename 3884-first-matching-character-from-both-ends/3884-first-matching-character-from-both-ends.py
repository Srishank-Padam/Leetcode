class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        res = float('inf')
        n = len(s)
        for i in range(n//2 +1):
            if s[i] == s[n - i - 1]:
                res = min(i,res)
        
        if res != float('inf'):
            return res
            
        return -1