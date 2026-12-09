class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for t in s.split():
            w, k = t.split("#")
            k = int(k)
            ans = ""
            for i in w:
                ans += chr((ord(i)- 97 - k)% 26 + 97)
            res.append(ans)
        
        return " ".join(res)

