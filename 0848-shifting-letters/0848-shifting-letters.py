class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        s1 = list(s)
        shift = 0

        for i in range(len(shifts)-1,-1,-1):
            shift = (shift + shifts[i])%26
            s1[i] = chr(((ord(s1[i]) - 97 + shift) % 26) + 97)
            
        
        return "".join(s1)