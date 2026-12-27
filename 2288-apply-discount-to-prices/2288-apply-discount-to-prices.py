class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        res = []
        for word in sentence.split():
            if word[0] == '$' and word[1::].replace(".",'').isnumeric():
                disc = (float(word[1::]) * discount) / 100
                price = float(word[1::]) - disc
                res.append(f"${price:.2f}")
            else:
                res.append(word)
        
        return " ".join(res)
