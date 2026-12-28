class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        s_dict = {}
        t_dict = {}
        diff = 0
        i = 0
        while i < len(s):
            s_dict[s[i]] = i
            t_dict[t[i]] = i
            i += 1
        
        for i, v in s_dict.items():
            if i in t_dict:
                diff += abs(v - t_dict[i])
        
        return diff