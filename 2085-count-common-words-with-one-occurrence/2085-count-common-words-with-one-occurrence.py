class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        n1 = len(words1)
        n2 = len(words2)
        freq1 = {}
        freq2 = {}
        ans = 0

        for i in range(n1):
            freq1[words1[i]] = freq1.get(words1[i], 0) + 1
        for i in range(n2):
            freq2[words2[i]] = freq2.get(words2[i], 0) + 1
        
        for i in range(n1):
            if freq1.get(words1[i], 0) == 1 and freq2.get(words1[i], 0) == 1:
                ans += 1
        
        return ans