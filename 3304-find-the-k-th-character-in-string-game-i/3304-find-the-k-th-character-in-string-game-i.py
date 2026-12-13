class Solution:
    def kthCharacter(self, k: int) -> str:
        word = "a"

        while len(word) < k:
            new_word = ''
            for ch in word:
                new_word += chr((ord(ch) - 97 + 1)%26 + 97)
            
            word += new_word
        
        return word[k-1]
