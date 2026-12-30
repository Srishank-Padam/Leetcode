class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        seen = set()
        for i, ch in enumerate(arr):
            if ch in seen:
                freq.pop(ch, None)
            else:
                seen.add(ch)
                freq[ch] = i
        
        return list(freq)[k-1] if len(freq) >= k else ""